# Desk brief, Thursday, December 3, 2026

Built by run_data.py. Work for the run, not for publication.

## Steps
- **intraday**: ok in 26s (GitHub Actions). GLOBAL week and month: hourly from TradingView, brent, gold_usd, dxy, btc
- **rates**: ok in 0s (GitHub Actions). Rates: VIX to 2026-12-02 (18.38).
- **valuation**: ok in 22s (GitHub Actions). LLY: $1.33tn, P/E (last 12 months) 44.1, Forecast P/E (fiscal 2026) 39.5 (the four quarters to Sep 2026)
- **movers**: ok in 17s (GitHub Actions). Market values: 39 of 39 updated
- **calendar**: ok in 0s (GitHub Actions). 2027-02-10 LLY results  2026-12-31
- **indicators**: ok in 0s (GitHub Actions). indicators: 49 series; EGX30 down, RSI 50.3
- **fairvalue**: ok in 1s (GitHub Actions). fair value: 53 stocks, k 16.4%, median P/E 9.7; cheapest AMOC +98%, ORWE +75%, MASR +73%; dearest ARAB -66%, MOIN -67%, BTFH -69%
- **views**: ok in 0s (GitHub Actions). Views: nothing to change.
- **results**: ok in 57s (GitHub Actions). 
- **news**: ok in 173s (GitHub Actions). 
- **leads**: ok in 77s (GitHub Actions). 
- **sources**: english.mubasher.info: 54 failed, 0 needed a retry (fetch_intraday.py, fetch_valuation.py, fetch_movers.py); query2.finance.yahoo.com: 2 failed, 0 needed a retry (fetch_intraday.py); home.treasury.gov: 1 failed, 0 needed a retry (fetch_rates.py); data.sec.gov: 7 failed, 0 needed a retry (results_due.py); news.google.com: 3 failed, 36 needed a retry (stock_news.py).

## What moved (latest close against the one before)
- EGX30 51,108.50 (-0.64%); EGX70 EWI 17,587.40 (-1.01%); USD/EGP 54.00 (-0.14%); Gold 21K 5,770.00 (+0.52%); Brent 95.33 (+0.57%); S&P 500 7,401.26 (-0.04%); Nasdaq 24,689.01 (-0.45%); Bitcoin 56,217.00 (-5.95%)
- Desk stocks that moved 3% or more (each needs its leads opened and a stock line in the research log): MFPC +5.9%, FWRY -3.4%, INTC -3.3%, NVDA -3.2%.
- Trend and momentum worth a mention (description only, never a reason on its own):
    - JUFO: In a downtrend: below its 50-day average, which is below the 200-day; RSI 39, neither stretched nor washed out; the 50-day average crossed below the 200-day today.
    - AMZN: In an uptrend: above its 50-day average, which is above the 200-day; RSI 54, neither stretched nor washed out; momentum turned up today (MACD crossed its signal line).
    - V: In an uptrend: above its 50-day average, which is above the 200-day; RSI 63, neither stretched nor washed out; momentum turned up today (MACD crossed its signal line).
    - XOM: No clear trend: 3.5% below its 50-day average and 3.7% above the 200-day; RSI 46, neither stretched nor washed out; momentum turned up today (MACD crossed its signal line).

## Movers that still need a reason (top five each way, 5% or more)
- EGX COPR (Cooper for Commercial Investment & Real Estate Development) +9.7%; EGX IEEC (Industrial & Engineering Enterprises) +7.0%; EGX MFPC (Misr Fertilizers Production Company MOPCO) +5.9%; EGX CRST (Creast mark For Contracting) -13.9%; EGX HBCO (Heibco for Commercial Investments & Real Estate Development) -10.0%; EGX GTWL (Golden Textiles & Clothes Wool) -6.4%; EGX CSAG (Canal Shipping Agencies) -6.3%; US SMMT (Summit Therapeutics) +17.9%; US QNT (Quantinuum) +12.2%; US CACI (CACI International) +7.7%; US SN (SharkNinja) +6.5%; US GH (Guardant Health) +6.4%; US MDB (MongoDB) -19.4%; US SWKS (Skyworks Solutions) -8.4%; US ALAB (Astera Labs) -8.3%; US F (Ford Motor) -6.9%; US NTAP (NetApp) -6.8%

Leads for them (open before using; never guess a reason):
```
EGX: Mubasher's list failed (HTTP Error 401: Unauthorized); reading the session from TradingView
EGX: 2026-12-02 (TradingView's closes; Mubasher's list refused), 193 stocks
EGX week and month: EGX stocks trading at least EGP 1m a day on average (202)
US: 2026-12-02, 851 companies
US week and month: US companies worth $10bn or more (851)
EGX30 heatmap: 2026-12-02, 31 members
US heatmap: 2026-12-02, 100 members
Market values: 39 of 39 updated

# EGX 2026-12-02
## COPR +9.7%  Cooper for Commercial Investment & Real Estate Development
- no headlines found
## IEEC +7.0%  Industrial & Engineering Enterprises
- no headlines found
## MFPC +5.9%  Misr Fertilizers Production Company MOPCO
- no headlines found
## IRON +5.0%  Egyptian Iron & Steel
- no headlines found
## EGCH +4.1%  Egyptian Chemical Industries
- no headlines found
## CRST -13.9%  Creast mark For Contracting
- no headlines found
## HBCO -10.0%  Heibco for Commercial Investments & Real Estate Development
- no headlines found
## GTWL -6.4%  Golden Textiles & Clothes Wool
- no headlines found
## CSAG -6.3%  Canal Shipping Agencies
- no headlines found
## ALUM -4.7%  Arab Aluminum Co
- no headlines found

# US 2026-12-02
## SMMT +17.9%  Summit Therapeutics
- Thu 03 Dec | TIKR.com | Summit Therapeutics Soars 13% on Wolfe Upgrade After Lung Cancer Drug Beats Keytruda
  https://www.tikr.com/blog/summit-therapeutics-soars-13-on-wolfe-upgrade-after-lung-cancer-drug-beats-keytruda
  > - Summit Therapeutics rose 13% on a Wolfe Research upgrade after ivonescimab beat Merck’s Keytruda in a global lung cancer trial. - The benefit held in Asia and western countries, answering the biggest doubt about ivonescimab’s China data.
- Wed 02 Dec | Barron's | U.S. Markets Ended Wednesday Mixed As Summit Therapeutics Led, MongoDB Lagged
  https://www.barrons.com/articles/u-s-markets-ended-wednesday-mixed-as-summit-therapeutics-led-mongodb-lagged-8e3c872b
  (page: did not load (401))
- Wed 02 Dec | marketscreener.com | Summit Therapeutics Shares Climb After Upgrade From Wolfe
  https://www.marketscreener.com/news/summit-therapeutics-shares-climb-after-upgrade-from-wolfe-ce7851dcd188f427
  (page: did not load (403))
- Wed 02 Dec | TradingKey | Summit Therapeutics Inc Stock (SMMT) Moved Up by 16.01% on Dec 2: Facts Behind the Movement
  https://www.tradingkey.com/news/market-movers/262331807-market-movers-smmt-20261202
  > Summit Therapeutics Inc Stock (SMMT) Moved Up by 16.01% on Dec 2: Facts Behind the Movement Summit Therapeutics Inc (SMMT) moved up by 16.01%. The Pharmaceuticals & Medical Research sector is up by 1.89%.
## QNT +12.2%  Quantinuum
- Thu 03 Dec | TipRanks | Quantinuum Stock (QNT) Surged 12%+ on December 2. Here’s Why
  https://www.tipranks.com/news/quantinuum-stock-qnt-surged-12-on-december-2-heres-why
  (page: did not load (403))
- Thu 03 Dec | TIKR.com | Quantinuum Soars 12% on Real-Time GPU Decoding Breakthrough: “The Quantum Industry’s First”
  https://www.tikr.com/blog/quantinuum-soars-12-on-real-time-gpu-decoding-breakthrough-the-quantum-industrys-first?ref=tikrblog
  > - Quantinuum shares jumped 12% after it showed a fault-tolerant computation guided by real-time GPU decoding. - The result is a real step toward its 2029 Apollo computer, and it raises the bar for IonQ and Rigetti.
- Thu 03 Dec | Yahoo Finance | What Could Quantinuum (QNT) First Fault Tolerant Quantum Breakthrough Mean?
  https://finance.yahoo.com/technology/ai/articles/could-quantinuum-qnt-first-fault-011417952.html
  > - Quantinuum (NasdaqGM:QNT) reports achieving the first universal fault tolerant logical quantum computation using real time GPU decoding on its Helios system. - The firm integrates active error correction directly into live quantum workflows, targeting scalable fault tolerant processing for general purpose algorithms.
- Thu 03 Dec | Yahoo Finance | Quantinuum (QNT) Stock Looks Fully Priced On Book Value
  https://finance.yahoo.com/markets/stocks/articles/quantinuum-qnt-stock-looks-fully-002021941.html
  > Quantinuum has just delivered a sharp rebound, with the stock price moving quickly enough to make investors ask whether that market value still lines up with the company's book value.
## CACI +7.7%  CACI International
- Thu 03 Dec | MarketBeat | Rep. William R. Keating Unloads Shares of CACI International, Inc. (NYSE:CACI)
  https://www.marketbeat.com/instant-alerts/congress-rep-william-r-keating-unloads-shares-of-caci-international-inc-nyse-caci-2026-12-03/
  > Keating Unloads Shares of CACI International, Inc. Keating disclosed selling $1,001–$15,000 of CACI International shares on November 6; the filing also reported sales in 10 other stocks on the same date.
- Wed 02 Dec | Yahoo! Finance Canada | CACI International, Inc. (CACI) Stock Forecasts
  https://ca.finance.yahoo.com/research/reports/ARGUS_3924_QuantitativeReport_1796169600000
  (page: only 4 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Wed 02 Dec | GuruFocus | CACI International (CACI) Stock: Modestly Overvalued at $679 Despite Strong Profitability
  https://www.gurufocus.com/news/9236147/caci-international-caci-stock-modestly-overvalued-at-679-despite-strong-profitability
  (page: did not load (403))
- Wed 02 Dec | kalkine.com | CACI International (NYSE:CACI) Climbs 7% With $34.0 Billion Backlog and Raised Fiscal 2027 Guidance in View
  https://kalkine.com/news/industrials/caci-international-nysecaci-climbs-7-with-340-billion-backlog-and-raised-fiscal-2027-guidance-in-view
  > - CACI shares are trading up 7.44% at $677.37 today. - First-quarter fiscal 2027 Revenue was about $2.47 billion, up 8.2%. - Contract awards totaled $4.8 billion, a book-to-bill ratio of 2.0. - Fiscal 2027 revenue guidance was raised to $10.7 billion to $10.9 billion.
## SN +6.5%  SharkNinja
- Wed 02 Dec | GuruFocus | SharkNinja Inc (SN) Shares Surge 6.5% -- What GF Score of 83 Tells Investors
  https://www.gurufocus.com/news/9236143/sharkninja-inc-sn-shares-surge-65-what-gf-score-of-83-tells-investors
  (page: did not load (403))
- Wed 02 Dec | kalkine.com | SharkNinja (NYSE:SN) Reports Third Quarter Results and Raised 2026 Outlook Alongside Tariff Refunds: Stock Sees Elevated Volume
  https://kalkine.com/news/consumer/sharkninja-nysesn-reports-third-quarter-results-and-raised-2026-outlook-alongside-tariff-refunds-stock-sees-elevated-volume
  > - SharkNinja joined the S&P 500 before trading opened on December 2, 2026, and launched a new Shark Jet hair dryer. - Third quarter 2026 net sales were $1.98 billion, and Net Income was $338.4 million, or $2.39 per diluted share. [Figures on the page: nine months; one quarter. Check which one each figure is.]
- Wed 02 Dec | Quiver Quantitative | SharkNinja rises as S&P 500 addition appears to lift shares
  https://www.quiverquant.com/news/SharkNinja+rises+as+S&P+500+addition+appears+to+lift+shares
  > SharkNinja (SN) is up 3.1% today. Here is some analysis on what might have caused this price movement. Analysis: The most likely catalyst is SharkNinja’s addition to the S&P 500, which became effective before the open on December 2, 2026 and can drive buying from index funds and benchmark-tracking investors.
- Wed 02 Dec | Trefis | Why Is Everybody Paying A Premium For SharkNinja Stock?
  https://www.trefis.com/stock/sn/articles/630427/why-is-everybody-paying-a-premium-for-sharkninja-stock/2026-12-02
  > Why Is Everybody Paying A Premium For SharkNinja Stock? For questions about this article or underlying research, email help@trefis.com. SharkNinja (SN) shares now cost about 40 times the past year’s earnings, against about 22 times for the S&P 500.
## GH +6.4%  Guardant Health
- Thu 03 Dec | Briefs Finance | Guardant, D3 Bio Partner on KRAS Oncology Programs
  https://www.briefs.co/news/guardant-health-teams-with-d3-bio-for-3-year-oncology-push-a/
  > - Guardant Health and D3 Bio inked a three-year collaboration pairing D3 Bio's oncology pipeline with Guardant's blood and tissue tests, data capabilities and pharma expertise.
- Thu 03 Dec | Nasdaq | Guardant Health, D3 Bio Forms Partnership To Support Cancer Drug Development
  https://www.nasdaq.com/articles/guardant-health-d3-bio-forms-partnership-support-cancer-drug-development
  (page: did not load (403))
- Thu 03 Dec | TipRanks | Guardant Health enters partnership to support D3 Bio’s oncology development
  https://www.tipranks.com/news/the-fly/guardant-health-enters-partnership-to-support-d3-bios-oncology-development-thefly-news
  (page: did not load (403))
- Thu 03 Dec | Investing.com India | Guardant Health, D3 Bio form 3-year oncology partnership By Investing.com
  https://in.investing.com/news/stock-market-news/guardant-health-d3-bio-form-3year-oncology-partnership-93CH-5736652
  (page: did not load (403))
## MDB -19.4%  MongoDB
- Thu 03 Dec | Barron's | Nvidia, Marvell, Astera Labs, Berkshire, MongoDB, and More Stocks That Explain Today’s Market
  https://www.barrons.com/articles/stock-movers-99e4865e
  (page: did not load (401))
- Thu 03 Dec | TipRanks | MongoDB Earnings Call Signals Strong Growth and AI Momentum
  https://www.tipranks.com/news/company-announcements/mongodb-earnings-call-signals-strong-growth-and-ai-momentum
  (page: did not load (403))
- Wed 02 Dec | GuruFocus | MongoDB (MDB) Stock: A Comprehensive Look at Its Intrinsic Value
  https://www.gurufocus.com/news/9236184/mongodb-mdb-stock-a-comprehensive-look-at-its-intrinsic-value
  (page: did not load (403))
- Wed 02 Dec | Barron's | MongoDB Stock: Beats Expectations and Raised Guidance but Is Still Sinking.
  https://www.barrons.com/articles/mongodb-earnings-stock-price-f0514c21
  (page: did not load (401))
## SWKS -8.4%  Skyworks Solutions
- Thu 03 Dec | Investing.com India | Form 4 Skyworks Solutions Inc: Robert A. Bruggeworth (Director) For: 1 December
  https://in.investing.com/news/stock-market-news/form-4-skyworks-solutions-inc-robert-a-bruggeworth-director-for-1-december-93CH-5736943
  (page: did not load (403))
- Thu 03 Dec | Investing.com South Africa | Skyworks Solutions at UBS tech conference: deal bets on broader RF growth By Investing.com
  https://za.investing.com/news/stock-market-news/skyworks-solutions-at-ubs-tech-conference-deal-bets-on-broader-rf-growth-93CH-4607395
  (page: did not load (403))
- Wed 02 Dec | GuruFocus | Skyworks Solutions Inc (SWKS) Stock Down 8.4% -- Now Undervalued? GF Score: 81/100
  https://www.gurufocus.com/news/9236227/skyworks-solutions-inc-swks-stock-down-84-now-undervalued-gf-score-81100
  (page: did not load (403))
- Wed 02 Dec | GuruFocus | Skyworks Solutions (SWKS) Stock: Modestly Undervalued Despite Today's 8.36% Drop
  https://www.gurufocus.com/news/9236131/skyworks-solutions-swks-stock-modestly-undervalued-despite-todays-836-drop
  (page: did not load (403))
## ALAB -8.3%  Astera Labs
- Thu 03 Dec | Barron's | Nvidia, Marvell, Astera Labs, Berkshire, MongoDB, and More Stocks That Explain Today’s Market
  https://www.barrons.com/articles/stock-movers-99e4865e
  (page: did not load (401))
- Wed 02 Dec | GuruFocus | Astera Labs Inc (ALAB) Stock Down 8.3% -- Now Undervalued? GF Score: 38/100
  https://www.gurufocus.com/news/9236141/astera-labs-inc-alab-stock-down-83-now-undervalued-gf-score-38100
  (page: did not load (403))
```

## Results to record (results_due.py)
## Out and not yet recorded: write lastResults, and for an Egyptian stock run set_results.py
### CLHO
- Tue 01 Dec | آراب فاينانس | تقلُص أرباح مستشفي كليوباترا في ثلاثة أشهر
  https://www.arabfinance.com/ar/news/44101
- Mon 30 Nov | آراب فاينانس | Cleopatra Hospital Company’s consolidated profits down 16% YoY in 2022
  https://www.arabfinance.com/en/news/2412
- lastResults written but set_results.py not run, so the P/E is still on the old quarter: TMGH, PHDC, SWDY, FWRY, HRHO, JUFO, ALCN, MFPC, EAST, EFIH, AMOC, SKPC, EFID.
- Already recorded: WMT, COMI, ABUK, ETEL, ORAS, EMFD, BQDC, EGAL.

## Coming up (seven days)
- 2026-12-07 GOOGL dividend
- 2026-12-09 AVGO results (expected)
- 2026-12-10 COST results (expected)

## Views
    Views: nothing to change.

## Fair value
- Changed since the last run: ETEL +32% -> +59% (medium -> low); ORHD +25% -> +29% (high -> medium); CSAG +7% -> +28% (medium -> medium); ADIB +24% -> +27% (medium -> high); SCEM +17% -> +22% (high -> medium); GBCO +1% -> +15% (high -> medium); RAYA -26% -> -5% (medium -> medium); ZMID +1% -> -23% (medium -> medium); ARAB -67% -> -66% (medium -> low).
- Figures to check before trusting (a P/E under 3 or upside above 80%): AMOC (P/E 4.6, +98%).
- In the ten cheapest or dearest with no note: ORWE, EMFD, EAST, MCQE, QNBE, PHAR, MTIE, MHOT, ZMID, AMIA, BINV.

## Due today
- Nothing beyond the daily steps.

## News leads by stock (stock_news.py; all leads for stocks that moved 2% or more, three for the rest)
News leads for the last 2 days, 2026-12-03. Open each story before using it.
## COMI  (8 leads)
- Wed 02 Dec | هير نيوز | البنك التجاري الدولي يطلق إطار "تفعيل الأثر" لقياس انعكاس الأثر البيئي والمجتمعي على الأداء المالي للمؤسسات المصرفية
  https://www.her-news.com/136160
  > البنك التجاري الدولي يطلق إطار "تفعيل الأثر" لقياس انعكاس الأثر البيئي والمجتمعي على الأداء المالي للمؤسسات المصرفية في إطار استراتيجية البنك التجاري الدولي – مصر (CIB) لدمج الاستدامة في قرارات التمويل وإدارة الأعمال، أطلق البنك إطار «تفعيل الأثر»، الذي يستهدف تقييم انعكاس معايير الاستدامة على الأداء المالي للمؤسسات المصرفية.
- Wed 02 Dec | بوابة أخبار اليوم الإلكترونية | المؤسسة العلاجية ومؤسسة البنك التجاري الدولي
  https://akhbarelyom.com/Tags/NewsTagList/1994027/1/المؤسسة-العلاجية-ومؤسسة-البنك-التجاري-ال
  (page: only 9 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Wed 02 Dec | سي نيوز | خبير : اندماج «موبكو» و«أبو قير» يخلق كيانًا ينافس «التجاري الدولي» على الوزن النسبي بمؤشر EGX30
  https://www.cnewsarab.com/خبير-اندماج-موبكو-وأبو-قير-يخلق-كي/
  > خبير : اندماج «موبكو» و«أبو قير» يخلق كيانًا ينافس «التجاري الدولي» على الوزن النسبي بمؤشر EGX30
## TMGH  (8 leads)
- Thu 03 Dec | شبكة تواصل الإخبارية | استثمارات بمليار دولار.. طلعت مصطفى تطلق مشروعًا فندقيًا ضخمًا على النيل
  https://twaslnews1.twaslnews.com/8736733/
  (page: did not load (403))
- Thu 03 Dec | بوابة التكنولوجيا المالية | «طلعت مصطفى» تستهدف 750 مليون دولار إيرادات سنوية من «الضيافة» بحلول 2031
  https://fintechgate.net/259114
  > مضاعفة أرباح قطاع الضيافة الفندقية «طلعت مصطفى» تستهدف 750 مليون دولار إيرادات سنوية من «الضيافة» بحلول 2031
- Thu 03 Dec | بوابة التكنولوجيا المالية | «طلعت مصطفى» تستهدف 800 مليون دولار مبيعات سكنية بمشروعها الجديد على النيل
  https://fintechgate.net/259113
  > «آيكون» تطور 3 فنادق فاخرة بالشراكة مع صندوق مصر السيادي «طلعت مصطفى» تستهدف 800 مليون دولار مبيعات سكنية بمشروعها الجديد على النيل
## ETEL  (8 leads)
- Thu 03 Dec | TelecomTalk | Tejas Optical Platform Goes Live on Telecom Egypt After 400 Gbps Validation
  https://telecomtalk.info/tejas-optical-platform-live-on-telecom-egypt/1014671/
  > Tejas Networks said on December 2 that its TJ1600 optical transport platform is live on Telecom Egypt’s network. The Indian equipment maker said the system went into service after testing its transmission performance and reliability at 400 Gbps against Telecom Egypt’s technical requirements.
- Thu 03 Dec | tele.net | Tejas Networks rolls out optical transport solution on Telecom Egypt's live network
  https://tele.net.in/national-news/tejas-networks-rolls-out-optical-transport-solution-on-telecom-egypts-live-network-12861706
  > Tejas Networks has announced that it has deployed its high-capacity optical transport solution on Telecom Egypt's live network, after extensive validation of its 400 Gigabits per second transmission performance against technical specifications.
- Wed 02 Dec | Briefs Finance | Tejas Networks Lands Live Deployment with Telecom Egypt to Boost Backbone Capacity
  https://www.briefs.co/news/tejas-networks-lands-live-deployment-with-telecom-egypt-to-b/
  > 2, 2026 in Bengaluru and Cairo, Tejas Networks announced its optical transport solution is live on Telecom Egypt's network after validating 400 Gbps performance and reliability against the operator's specs.
## SWDY  (7 leads)
- Wed 02 Dec | شرشال نيوز | مجلة أميركية ترصد توسّع الاستثمار السويدي في الجزائر.. ثلاثة مشاريع للمعادن والسيارات الكهربائية
  https://national.cherchellnews.dz/مجلة-أميركية-ترصّد-توسّع-الاستثمار-ال/
  > ثلاثة مشاريع صناعية للألمنيوم والحديد والصلب والسيارات الكهربائية تدرسها مجموعة «السويدي إليكتريك» في الجزائر، وفق تقرير نشرته مجلة «CEOWORLD» الأميركية في 30 نوفمبر 2026، خصصته لتحول نشاط المجموعة المصرية من الكابلات والتجهيزات الكهربائية إلى صناعات جديدة، تستهدف تعميق الإنتاج المحلي وتوسيع قاعدة الموردين.
- Wed 02 Dec | جريدة المال | «السويدي وطنية» تخطط لتحقيق مبيعات بقيمة 4 مليارات جنيه بنهاية 2026
  https://almalnews.com/2151229/«السويدي-وطنية»-تخطط-لتحقيق-مبيعات-بقيمة-4/
  > تستهدف "السويدي وطنية" للصناعات والمشروعات الهندسية تحقيق زيادة في مبيعاتها بنسبة 33% لتصل إلى نحو 4 مليارات جنيه بنهاية 2026، مقارنة مع حوالي 3 مليارات خلال 2025، وفقًا لما كشفه محمود صابر المدير المالي بالشركة، لـ«المال».
- Wed 02 Dec | آراب فاينانس | السويدي إليكتريك تصعد بأرباحها إلى 9.921 مليار جنيه بنهاية يونيو 2026
  https://www.arabfinance.com/ar/news/46584
  (page: only 14 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## ORAS  (1 leads)
- Tue 01 Dec | آراب فاينانس | Orascom Construction-Metito Consortium to develop $2.4B project in UAE
  https://www.arabfinance.com/en/news/4061
  (page: only 12 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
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
- Wed 02 Dec | Masrawy | فوري وسبيكة توقعان شراكة لتسهيل الاستثمار الرقمي في الذهب والفضة
  https://www.masrawy.com/news/news-banking/details/2026/12/2/3088098/فوري-وسبيكة-توقعان-شراكة-لتسهيل-الاستثمار-الرقمي-في-الذهب-والفضة
  > أعلنت شركة فوري، إحدى الشركات العاملة في التكنولوجيا المالية توقيع اتفاقية شراكة استراتيجية مع منصة سبيكة، المتخصصة في الاستثمار الرقمي في الذهب والفضة.
- Wed 02 Dec | بالبلدي | شراكة فوري وسبيكة: اتفاقية لدعم الاستثمار الرقمي في الذهب والفضة
  https://belbalady.net/7722443
- Wed 02 Dec | شبكة تواصل الإخبارية | «فوري» تتيح تمويل حسابات «سبيكة» للاستثمار في الذهب والفضة عبر فروعها
  https://twaslnews1.twaslnews.com/8686378/
- Wed 02 Dec | almotawwer.com | Fawry and Sabika Sign Strategic Partnership to Offer Integrated Digital Payment Solutions for Gold and Silver Investment
  https://almotawwer.com/english/336283/
- Wed 02 Dec | مجلة أرقام | فوري وسبيكة تتعاونان لإتاحة تمويل حسابات الاستثمار في الذهب والفضة عبر فروع فوري بلس
  https://arqam.news/614313/
## ABUK  (8 leads)
- Wed 02 Dec | المصري اليوم | أبوقير للأسمدة يهزم منتخب السويس بتروجيت في كأس عاصمة مصر (فيديو)
  https://www.almasryalyoum.com/news/details/4427209
  > أبوقير للأسمدة يهزم منتخب السويس بتروجيت في كأس عاصمة مصر (فيديو) حقق أبوقير للأسمدة الفوز على نظيره منتخب السويس بتروجيت، بهدفين دون رد، في المباراة التي جمعت بينهما مساء اليوم الأربعاء، في إطار مسابقة كأس عاصمة مصر.
- Wed 02 Dec | جريدة الدستور | أبوقير للأسمدة يفوز على منتخب السويس بتروجيت فى كأس عاصمة مصر
  https://www.dostor.org/5799570
  (page: did not load (403))
- Wed 02 Dec | بوابة أخبار اليوم الإلكترونية | سيراميكا وأبوقير للأسمدة
  https://m.akhbarelyom.com/Tags/NewsTagList/1976919/1/سيراميكا-وأبوقير-للأسمدة
  (page: only 0 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## HRHO  (5 leads)
- Wed 02 Dec | Vietnam.vn | هيرميس قيد الإنشاء: اكتشف جوهر الحرفية الفرنسية في هانوي.
  https://www.vietnam.vn/ar/hermes-in-the-making-kham-pha-tinh-hoa-thu-cong-phap-tai-ha-noi
  > هيرميس قيد الإنشاء: اكتشف جوهر الحرفية الفرنسية في هانوي. في الفترة من 27 نوفمبر إلى 6 ديسمبر 2026، ستقيم هيرميس معرضها الدولي، هيرميس في طور التكوين، في حديقة ثونغ نهات، هانوي، داعية الجمهور للدخول إلى عالم الحرفية للعلامة التجارية العالمية الفاخرة.
- Wed 02 Dec | آراب فاينانس | إي اف جي هيرميس تتم خدماتها الاستشارية للطرح العام الأولي للوطنية للطباعة
  https://www.arabfinance.com/ar/news/27150
  (page: only 15 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Wed 02 Dec | www.marketscreener.com | EFG-Hermes Brokerage Downgrades Jarir Marketing to Neutral, Lowers PT
  https://www.marketscreener.com/news/efg-hermes-brokerage-downgrades-jarir-marketing-to-neutral-lowers-pt-ce7851dcdc81f525
  (page: did not load (403))
## CLHO  (8 leads)
- Wed 02 Dec | عالم المال | البورصة تعلن تنفيذ صفقتين من الحجم الكبير على أسهم شركتي مستشفى كليوباترا ومدينة مصر للإسكان
  https://alamalmal.net/article/944784/البورصة-تعلن-تنفيذ-صفقتين-من-الحجم-الكبير
  > أعلنت البورصة المصرية عن تنفيذ صفقتين من الحجم الكبير على أسهم شركتي مستشفى كليوباترا ومدينة مصر للإسكان والتعمير بقيمة إجمالية 332 مليون جنيه، في إطار نظام الإثابة والتحفيز للعاملين.
- Wed 02 Dec | جريدة البورصة | تنفيذ صفقة على أسهم "كليوباترا" بـ296.9 مليون جنيه ضمن نظام الإثابة
  https://alborsaanews.com/2026/12/02/2010744
  > كشفت إدارة البورصة عن تنفيذ صفقة على أسهم مستشفى كليوباترا بقيمة إجمالية 296.9 مليون جنيه خلال جلسة اليوم، في إطار نظام الإثابة والتحفيز للعاملين. وجاء تنفيذ الصفقة ضمن نقل ملكية أسهم في إطار نظام الإثابة والتحفيز، على أسهم الشركة المصدرة لعدد 18,36 مليون سهم.
- Wed 02 Dec | أموال الغد | تنفيذ صفقة على 18.36 مليون سهم بـ«مستشفى كليوباترا» بقيمة 296.9 مليون جنيه
  https://amwalalghad.com/2026/12/02/تنفيذ-صفقة-على-18-36-مليون-سهم-بـمستشفى-كل/
  (page: only 40 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## JUFO  (8 leads)
- Wed 02 Dec | https://www.youlyou.com/ | الشركات العائلية تواجه اختبار الخلافة.. تجارب «العربي» و«جهينة» في إعداد الجيل الجديد
  https://www.youlyou.com/107972
  > - ناقش اليوم الأول من المؤتمر البحثي للشركات العائلية تحديات انتقال القيادة من المؤسسين إلى الأجيال الجديدة. - نجيب سميح ساويرس استعرض تجربة صاحب كشك في شبرا خلال حديثه عن المشروعات الصغيرة وعلاقتها بالحكومة. - هبة ثابت كشفت عن مسارين لإعداد انتقال القيادة في «جهينة»: تجهيز الشركة وتأهيل الجيل الثاني.
- Tue 01 Dec | أهل مصر | أسعار ألبان جهينة
  https://ahlmasrnews.com/tags/1465224/أسعار-ألبان-جهينة
  (page: only 14 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Tue 01 Dec | جريدة المال | جهينة ترفع أسعار الألبان اليوم .. سعر عبوة اللبن 1 لتر تصل لـ57 جنيهًا للمستهلك
  https://almalnews.com/2150929/جهينة-ترفع-أسعار-الألبان-اليوم-سعر-عبوة/
  > أخطرت شركة جهينة للتجار والموزعين بتطبيق زيادات جديدة على أسعار عدد من منتجات الألبان، اعتبارًا من اليوم الثلاثاء، وفقًا لقائمة الأسعار الجديدة التي أرسلتها الشركة إلى المتعاملين معها، وشملت الزيادات مجموعة من أصناف اللبن بأحجام وعبوات مختلفة.
## MFPC  (8 leads)
- Thu 03 Dec | شبكة تواصل الإخبارية | “موبكو وأبوقير” على أعتاب كيان موحد يعيد رسم خريطة قطاع الأسمدة
  https://twaslnews1.twaslnews.com/8736100/
  (page: did not load (403))
- Wed 02 Dec | بالبلدي | هاشم السيد: دراسة استحواذ بين موبكو وأبو قير للأسمدة لخلق كيان أكبر.. وطرح حصص من بنكي الأهلي ومصر مستقبلاً
  https://belbalady.net/7722567
  > كشف هاشم السيد، مساعد رئيس الوزراء والرئيس التنفيذي لوحدة الشركات المملوكة للدولة، عن دراسة تنفيذ عملية استحواذ بين شركتي موبكو وأبو قير للأسمدة، بهدف خلق كيان أكبر يدعم مؤشرات البورصة المصرية ويعزز فرص تصنيفها ضمن الأسواق الناشئة.
- Wed 02 Dec | بالبلدي | خبير : اندماج «موبكو» و«أبو قير» يخلق كيانًا ينافس «التجاري الدولي» على الوزن النسبي بمؤشر EGX30
  https://belbalady.net/7722566
  > قال حسام عيد، خبير أسواق المال، إن مقترح دمج شركتي مصر لإنتاج الأسمدة «موبكو» وأبو قير للأسمدة يمثل خطوة إيجابية ورائدة من شأنها تشكيل كيان اقتصادي قوي في قطاع الأسمدة والبتروكيماويات، بما يدعم زيادة الاستثمارات والطاقة الإنتاجية، ويعزز موارد الدولة من العملة الأجنبية.
- Wed 02 Dec | لحظات نيوز | وحدة الشركات المملوكة للدولة تدرس استحواذ موبكو لأبو قير للأسمدة
  https://nl7za.com/economy/وحدة-الشركات-المملوكة-للدولة-تدرس-استحواذ-موبكو-لأبو-قير-للأسمدة
  > كشف هاشم السيد، مساعد رئيس الوزراء والرئيس التنفيذي لوحدة الشركات المملوكة للدولة، أن الوحدة تدرس تنفيذ صفقة استحواذ بين شركتي موبكو وأبو قير للأسمدة، بهدف تكوين كيان أكبر يدعم مؤشرات البورصة المصرية ويعزز تصنيفها ضمن الأسواق الناشئة.
- Wed 02 Dec | صدى البلد | وحدة الشركات المملوكة للدولة: ندرس استحواذ بين موبكو وأبو قير للأسمدة
  https://www.elbalad.news/7203057
- Wed 02 Dec | موقع الموقع | الحكومة تدرس إنشاء كيان أكبر للأسمدة بالتكامل بين «موبكو» و«أبو قير»
  https://almawq3.com/الحكومة-تدرس-إنشاء-كيان-أكبر-للأسمدة-ب/
- Wed 02 Dec | Egypt Oil & Gas | Egypt Studies Merger of Fertilizer Giants MOPCO, Abu Qir
  https://egyptoil-gas.com/news/egypt-explores-consolidation-of-mopco-abu-qir-fertilizers/
- Wed 02 Dec | الشرق بلومبرغ | أسهم موبكو وأبو قير تقفز مع دراسة مصر جمعهما في كيان استثماري أكبر
  https://asharqbusiness.com/financial-markets/158774/مصر-تدرس-دمج-استثمارات-موبكو-وأبو-قير-في-كيان-أكبر/
## EAST  (1 leads)
- Wed 02 Dec | شبكة تواصل الإخبارية | لاتحاد السكندري يختتم استعداداته لمواجهة الشرقية للدخان بكأس عاصمة مصر
  https://twaslnews1.twaslnews.com/8673885/
  (page: did not load (403))
## EMFD  (3 leads)
- Wed 02 Dec | آراب فاينانس | 110% نموًا في أرباح إعمار مصر خلال 9 أشهر
  https://www.arabfinance.com/ar/news/20279
  (page: only 12 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Wed 02 Dec | آراب فاينانس | أرباح إعمار مصرالنصف سنوية تتجاوز الـ 3 مليارات جنيه
  https://www.arabfinance.com/ar/news/6599
  (page: only 12 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Tue 01 Dec | آراب فاينانس | Emaar Misr sees 119.2% YoY leap in consolidated profits in H1 2024
  https://www.arabfinance.com/en/news/17374
  (page: only 15 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## BQDC  (8 leads)
- Thu 03 Dec | intlbm | Mastercard and Banque du Caire strengthen collaboration to advance digital payments innovation in Egypt
  https://intlbm.com/2026/12/03/mastercard-and-banque-du-caire-strengthen-collaboration-to-advance-digital-payments-innovation-in-egypt/
  > Building on their strategic collaboration, Banque du Caire and Mastercard are further advancing payment innovation in Egypt, expanding the Bank’s card portfolio across consumer credit and debit cards. The collaboration reflects Banque du Caire’s continued focus on growing its retail and affluent banking businesses and reinforcing its position as one of Egypt’s leading banks.
- Thu 03 Dec | خبري نيوز | صافي أصول صندوق استثمار البنك الزراعي المصري وبنك القاهرة (الوفاق) ترتفع 37.2%
  https://khabrynews.com/216373/
  > إرتفع صافي أصول صندوق استثمار البنك الزراعي المصري وبنك القاهرة ذو العائد الدوري التراكمي- الوفاق بنحو 37.2% ، في الربع الثالث من العام الجاري 2026 ( للفترة من أول يوليو حتي نهاية سبتمبر) ، مقارنة بالربع الثاني من العام الحالي 2026 ( للفترة من أول أبريل حتي نهاية يونيو)، وفق تحليل أجراه موقع «خبري نيوز» ...
- Wed 02 Dec | شبكة تواصل الإخبارية | بنك القاهرة وماستركارد يطلقان مرحلة جديدة لتطوير المدفوعات الرقمية وتوسيع خدمات البطاقات في مصر
  https://twaslnews1.twaslnews.com/8716438/
  (page: did not load (403))
## EGAL  (5 leads)
- Thu 03 Dec | اخبارك نت | مصر للألومنيوم تخفض أسعار الخام 10 آلاف جنيه للطن خلال ديسمبر.. والتراجع يصل إلى 4.9% | أموال الغد
  https://www.akhbarak.net/news/details/49585470/4/مصر-للألومنيوم-تخفض-أسعار-الخام-10-آلاف-جنيه-للطن-خلال-ديسمبر-والتراجع-يصل-إلى-4-9-أموال-الغد
  > خفضت شركة مصر للألومنيوم أسعار خاماتها الموجهة للسوق المحلية خلال شهر ديسمبر 2026، بقيمة 10 آلاف جنيه للطن لمختلف الأصناف، مقارنة بمستويات الأسعار المسجلة في نوفمبر الماضي، لتتراوح نسب التراجع بين 4.4% و4.9%.
- Tue 01 Dec | آراب فاينانس | %160 نموًا بأرباح مصر للألومنيوم بنهاية سبتمبر 2024
  https://www.arabfinance.com/ar/news/20163
  (page: only 11 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Tue 01 Dec | آراب فاينانس | Egypt Aluminum’s profits hike 60% YoY in FY2023/24
  https://www.arabfinance.com/en/news/18745
  (page: only 11 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## AMOC  (1 leads)
- Wed 02 Dec | آراب فاينانس | أموك تضاعف أرباحها وتحقق 3.474 مليار جنيه بنهاية سبتمبر 2026
  https://arabfinance.com/ar/news/newdetails/أموك-تضاعف-أرباحها-وتحقق-3و474-مليار-جنيه-بنهاية-سبتمبر-2026
  (page: only 13 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## SKPC  (1 leads)
- Tue 01 Dec | آراب فاينانس | سيدي كرير للبتروكيماويات تستهدف 1.64 مليار جنيه أرباح خلال 2025
  https://www.arabfinance.com/ar/news/21513
  (page: only 13 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## AAPL  (8 leads)
- Wed 02 Dec | Fox Business | Warren Buffett's strategy for buying Apple stock shared by Liz Claman
  https://www.foxbusiness.com/video/6409165633112
  (page: only 60 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Wed 02 Dec | Nasdaq | Not Nvidia. Not Apple. This Is My Top "Magnificent Seven" Stock for 2027.
  https://www.nasdaq.com/articles/not-nvidia-not-apple-my-top-magnificent-seven-stock-2027
  (page: did not load (403))
- Wed 02 Dec | Yahoo Finance | Apple Stock Is Up 5 Months Straight. Time to Take Profits?
  https://finance.yahoo.com/markets/stocks/articles/apple-stock-5-months-straight-174228878.html
  > - Apple (AAPL) has gained five straight months and trades near $351, yet its 39 times earnings multiple sits close to its tracked high of 42. - Apple grabbed 57% of U.S. smartphone shipments last quarter, up from 50% a year earlier, even as total U.S.
## MSFT  (8 leads)
- Thu 03 Dec | FXLeaders | Microsoft Stock Near $477 as $677bn Backlog Tests $170bn AI Spending Bill
  https://www.fxleaders.com/news/2026/12/03/microsoft-stock-near-477-as-677bn-backlog-tests-170bn-ai-spending-bill/
  > Microsoft Stock Near $477 as $677bn Backlog Tests $170bn AI Spending Bill Microsoft (NASDAQ: MSFT) traded near $476.78 on the latest chart, up 0.64%, while still below $484.62 resistance. - Microsoft's stock is currently trading near $476.78, up 0.64%, but remains below the key resistance level of $484.62.
- Thu 03 Dec | Neowin | Microsoft shares PowerShell script and steps to remove Windows Update client broker
  https://news.google.com/rss/articles/CBMisgFBVV95cUxOSnNEZ0JybWhRaDU1RlFKNjA1c2NsOG1oSU1MbXFBTy05eVUyS1pVdTJmNThfWlVna3pJSGxfa04tVWtJOGVpVlBhM25BYkVveUhLeEtGLXlfdW1CZmh5SjNOUW5ubTFDNi0tRm83dmxDSzNGN2RXbmpNaHdtXzgzOWwtQXlwM29ZV1d
  (page: did not load (403))
- Thu 03 Dec | AD HOC NEWS | Microsoft stock gains 0.95% to EUR 438.53 before Xetra
  https://www.ad-hoc-news.de/boerse/news/vorboerse/microsoft-stock-gains-0-95-to-eur-438-53-before-xetra/70600416
  > Microsoft develops cloud services, productivity software, gaming products and artificial intelligence platforms. On Xetra, the stock closed at EUR 434.40 on Wednesday, December 2, 2026. Microsoft's business mix supports AI focus - Microsoft combines cloud services, productivity software, gaming and artificial intelligence platforms.
## NVDA  (8 leads)
- Thu 03 Dec | The Stanford Daily | Huang decisions: Students weigh in on Nvidia scandal
  https://stanforddaily.com/2026/12/02/jensen-huang-nvidia-scandal-reactions/
  > If you’ve been online in the past two weeks, you’ve likely been bombarded with memes about Nvidia CEO and co-founder Jensen Huang M.S. ’92 and his (multiple) extramarital entanglements — including one with an alleged Chinese spy, raising national security concerns. After Huang admitted to the affairs early last month, Nvidia stock plummeted $300 billion.
- Thu 03 Dec | TradingView | NVDA: Nvidia Stock Drops After Top Lawyer Contradicts Jensen Huang’s Chips & China Story
  https://www.tradingview.com/news/tradingview:75a74ae81094b:0-nvda-nvidia-stock-drops-after-top-lawyer-contradicts-jensen-huang-s-chips-china-story/
  > NVDA: Nvidia Stock Drops After Top Lawyer Contradicts Jensen Huang’s Chips & China Story - Nvidia slides 3%, extends losses ⚖️ Nvidia's Washington headache gets bigger - Nvidia stock NVDA dropped roughly 3.2% on Wednesday before shedding another 1% in extended trading as congressional scrutiny intensified.
- Thu 03 Dec | Business Insider | Jensen Huang says he didn't 'see clearly' Nvidia's place in geopolitics. Read his statement before his public testimony.
  https://www.businessinsider.com/jensen-huang-banking-committee-public-testimony-prepared-remarks-2026-12
  > Nvidia CEO Jensen Huang recognized a blind spot in his leadership in a prepared statement released by the US Senate Banking Committee on Wednesday night. "For over 30 years, I focused NVIDIA on moving technology forward and growing the company," Huang said in the statement.
- Thu 03 Dec | Bozeman Daily Chronicle | Asian stocks are mixed as the Nvidia inquiry widens in the US
  https://www.bozemandailychronicle.com/wire/business/asian-stocks-are-mixed-as-the-nvidia-inquiry-widens-in-the-us/article_9d2195cc-3f39-579e-99e6-18d0569ceff6.html
  (page: did not load (429))
- Thu 03 Dec | Briefs Finance | Jensen Huang's Return Boosts Nvidia Stock
  https://www.briefs.co/news/jensen-huang-s-whiplash-exit-and-return-puts-a-spotlight-on/
- Thu 03 Dec | Yahoo Finance | Jim Cramer flags a 'very tough call' for Nvidia stock investors
  https://finance.yahoo.com/markets/stocks/articles/jim-cramer-flags-very-tough-050300942.html
- Thu 03 Dec | Investor's Business Daily | Dow Jones Futures Fall As Salesforce Leads Earnings Movers; Nvidia's Huang Faces Senate Hearing
  https://www.investors.com/market-trend/stock-market-today/dow-jones-futures-salesforce-snowflake-earnings-movers-nvidia-ceo-jensen-huang-faces-senate-hearing/
- Thu 03 Dec | Fortune | Jensen Huang holds $52.5 million less in Nvidia stock than he did in September, and his filings don’t explain why
  https://fortune.com/2026/12/02/jensen-huang-nvidia-less-stock-testimony/
## AMZN  (8 leads)
- Thu 03 Dec | MarketBeat | Amazon.com (NASDAQ:AMZN) Stock Sale Disclosed by Rep. William R. Keating
  https://www.marketbeat.com/instant-alerts/congress-amazoncom-nasdaq-amzn-stock-sale-disclosed-by-rep-william-r-keating-2026-12-03/
  > Amazon.com (NASDAQ:AMZN) Stock Sale Disclosed by Rep. Keating disclosed selling $15,001–$50,000 of Amazon shares on November 6; the filing also reported sales in 10 other companies that day. - Amazon’s latest quarterly results fell slightly short of expectations: EPS was $1.89 versus the $1.97 consensus, and revenue was $201.94 billion versus $202.22 billion.
- Thu 03 Dec | JournalArta | travel document listings launch on Amazon with more than 60 options
  https://journalarta.com/en/2026/12/03/amazon-adds-travel-documents-as-ivisa-launches-more-than-60-listings/
  > Amazon adds travel documents as iVisa launches more than 60 listings and Canadian passport holders can buy travel document services through Amazon's U.S. The offering includes more than 60 listings covering dozens of destinations. Customers can purchase a service using their existing Amazon account and payment method.
- Thu 03 Dec | FourWeekMBA | Amazon Paid $18 a Share for One Medical; Stock Up 174%
  https://fourweekmba.com/ai-amazon-paid-18-a-share-for-one-medical-stock-up-174/
  (page: did not load (403))
## GOOGL  (8 leads)
- Thu 03 Dec | TradingKey | Alphabet Announces $17 Billion Data Center Investment as Rising CapEx Halts Stock at $300, Risking Further 10% Downside
  https://www.tradingkey.com/analysis/stocks/us-stocks/262332817-alphabet-capex-ai-google-googl-goog-price-prediction-tradingkey
  > Alphabet Announces $17 Billion Data Center Investment as Rising CapEx Halts Stock at $300, Risking Further 10% Downside On Eastern Time December 2, Alphabet announced a $17 billion AI data center investment in Georgia, fueling investor anxieties over surging CapEx and cash-burn. Alphabet shares fell 2.8% to close at $291.63, struggling at the $300 resistance.
- Thu 03 Dec | CryptoRank | Alphabet Class A (Securitize Tokenized Stock): Funding, Investors, Team and Key Events
  https://cryptorank.io/price/alphabet-class-a-securitize-tokenized-stock
  (page: did not load (403))
- Thu 03 Dec | Yahoo Finance | Alphabet (GOOGL) Stock Looks Reasonable Given Its Cash Flow Outlook
  https://finance.yahoo.com/markets/stocks/articles/alphabet-googl-stock-looks-reasonable-043158678.html
  > Alphabet has had a strong multi year share price run alongside heavy spending on AI infrastructure. This puts the spotlight squarely on whether the cash it can generate over time is enough to support today's US$291.63 price.
- Thu 03 Dec | Coingecko | GOOGL to PHP: Alphabet Class A (Securitize Tokenized Stock) Price in Philippine Peso
  https://www.coingecko.com/en/coins/alphabet-class-a-securitize-tokenized-stock/php
  (page: did not load (403))
- Thu 03 Dec | Investing.com UK | Form 4 Alphabet Inc Class A: Brin Sergey (Director, 10% Owner) For: 30 November
  https://uk.investing.com/news/stock-market-news/form-4-alphabet-inc-class-a-brin-sergey-director-10-owner-for-30-november-93CH-5015183
- Thu 03 Dec | TipRanks | Alphabet Stock (GOOGL) Forecast – Analysts Remain Bullish Despite Ongoing Concerns
  https://www.tipranks.com/news/alphabet-stock-googl-forecast-analysts-remain-bullish-despite-ongoing-concerns
- Thu 03 Dec | MEXC | Google Earnings Date: When Does Alphabet Report Earnings? Time, Results History and Stock Reaction
  https://www.mexc.com/learn/article/google-alphabet-earnings-date-time-results-history
- Thu 03 Dec | www.equiti.com | Alphabet Stock Forecast: AI Spending Weighs on GOOGL
  https://www.equiti.com/sc-en/news/stock-market/alphabet-stock-forecast-ai-spending-google-cloud/
## META  (8 leads)
- Thu 03 Dec | AD HOC NEWS | Meta Platforms stock gains 0.90% to EUR 596.95 before Xetra
  https://www.ad-hoc-news.de/boerse/news/vorboerse/meta-platforms-stock-gains-0-90-to-eur-596-95-before-xetra/70600506
  > Meta Platforms stock traded at EUR 596.95 on Lang & Schwarz at 07:53 CET on Thursday, December 3, 2026, 0.90 percent above the Xetra close of EUR 591.60 on Wednesday, December 2. AI spending meets advertising growth
- Thu 03 Dec | Investing.com India | Form 4 Meta Platforms Inc: Javier Olivan (COO) For: 30 November
  https://in.investing.com/news/stock-market-news/form-4-meta-platforms-inc-javier-olivan-coo-for-30-november-93CH-5736569
  (page: did not load (403))
- Thu 03 Dec | Investing.com | Meta COO Javier Olivan sells $925,000 in company stock
  https://www.investing.com/news/insider-trading-news/meta-coo-javier-olivan-sells-925000-in-company-stock-93CH-5062969
  (page: did not load (403))
## TSLA  (8 leads)
- Thu 03 Dec | Wisevoter | Gerber Warns Tesla Stock Above $420 Complicates SpaceX Merger
  https://wisevoter.com/world/us/2026/12/03/gerber-tesla-spacex-merger-stock-price
  > Gerber Warns Tesla Stock Above $420 Complicates SpaceX Merger Investor Ross Gerber says a higher Tesla share price could make a Tesla-SpaceX combination harder to complete, while Gary Black questions the deal's benefits for Tesla shareholders. 3, 2026 in Public Companies by Wisevoter Business Desk
- Thu 03 Dec | Benzinga | TSLA Stock Soaring Over $420 Could Make Tesla, SpaceX Merger Trickier, Warns Ross Gerber: ‘Just Merge and
  https://www.benzinga.com/markets/tech/26/12/63819509/tsla-stock-over-420-make-tesla-spacex-merger-trickier-warns-ross-gerber
  (page: did not load (403))
- Thu 03 Dec | CryptoRank | StoneX Reaffirms Bullish Thesis for Tesla Stock Price Prediction 2027 Amid SpaceX Merger Deal
  https://cryptorank.io/news/feed/2a00f-stonex-reaffirms-bullish-thesis-for-tesla-stock-price-prediction-2027-amid-spacex-merger-deal
  (page: did not load (403))
## JPM  (8 leads)
- Thu 03 Dec | MarketBeat | JPMorgan Chase & Co. (NYSE:JPM) Stock Sale Disclosed by Rep. William R. Keating
  https://www.marketbeat.com/instant-alerts/congress-jpmorgan-chase-co-nyse-jpm-stock-sale-disclosed-by-rep-william-r-keating-2026-12-03/
  > JPMorgan Chase & Co. (NYSE:JPM) Stock Sale Disclosed by Rep. Keating disclosed selling $15,001–$50,000 of JPMorgan Chase shares on November 6 from his FOCUS PARTNERS IRA. - JPMorgan reported quarterly EPS of $5.75, below the $5.94 consensus, and revenue of $50.17 billion, also below expectations; revenue nevertheless rose 8.1% year over year.
- Thu 03 Dec | 머니투데이 | 'Stocks and bonds are no longer enough' — JPMorgan outlines investment strategy for AI era
  https://www.mt.co.kr/en/stock/2026/12/03/2026120315221418427
  > Rising productivity driven by the adoption of artificial intelligence (AI) is expected to boost returns in global stock and bond markets over the next 10 to 15 years, according to a new outlook.
- Thu 03 Dec | Investing.com | Aurora Innovation stock gets JPMorgan coverage initiation with $7 target
  https://www.investing.com/news/analyst-ratings/aurora-innovation-stock-gets-jpmorgan-coverage-initiation-with-7-target-93CH-5063329
  (page: did not load (403))
## XOM  (8 leads)
- Thu 03 Dec | Egypt Oil & Gas | ExxonMobil Inspects Venezuelan Oil Project Ahead of Potential Return
  https://egyptoil-gas.com/news/exxonmobil-inspects-venezuelan-oil-project-ahead-of-potential-return/
  > ExxonMobil has inspected the Petromonagas heavy crude project in Venezuela’s Orinoco Belt as part of its assessment of potential investment opportunities in the country, Reuters reported, citing six people familiar with the visit The project, in which Russian state-owned Roszarubezhneft holds a minority stake, was previously expropriated from Exxon.
- Thu 03 Dec | The Globe and Mail | Will ExxonMobil's Growth Strategy Boost Cash Flows Through 2030?
  https://www.theglobeandmail.com/investing/markets/stocks/XOM-N/pressreleases/9103865/will-exxonmobil-s-growth-strategy-boost-cash-flows-through-2030/
  > Will ExxonMobil's Growth Strategy Boost Cash Flows Through 2030? ExxonMobil Holdings Corporation XOM has reaffirmed its strategic plans to deliver substantial earnings and cash flow growth through 2030, supported by its high-quality asset portfolio and operational efficiencies. [Figures on the page: one quarter; attributable to shareholders. Check which one each figure is.]
- Thu 03 Dec | The Guardian Nigeria News | Esso deploys ExxonMobil’s Proxxima technology for Usan deepwater project
  https://guardian.ng/business-services/esso-deploys-exxonmobils-proxxima-technology-for-usan-deepwater-project/
  > Esso Exploration and Production Nigeria (Offshore East) Limited, operator of the OML 138 deepwater block, has deployed ExxonMobil‘s proprietary Proxxima polyolefin thermoset resin system for subsea thermal insulation in the Usan Infill Project.
## AVGO  (8 leads)
- Thu 03 Dec | FourWeekMBA | Broadcom Paid $44.50 a Share for CA; Its Stock Is Now 15.5x
  https://fourweekmba.com/ai-broadcom-paid-44-50-a-share-for-ca-its-stock-is-now-15-5x/
  (page: did not load (403))
- Thu 03 Dec | Yahoo Finance | Broadcom (AVGO) Stock Gets Fair Value Trim As AI Optimism Meets Valuation Caution
  https://finance.yahoo.com/markets/stocks/articles/broadcom-avgo-stock-gets-fair-001659176.html
  > Broadcom's modeled fair value price target has shifted to US$521.05 from US$531.85, pointing to a slightly more conservative view on upside. Analysts link this adjustment to the tug of war between enthusiasm for AI related growth and custom silicon, as well as more cautious views on valuation and competitive risks.
- Wed 02 Dec | Yahoo Finance | What to Watch When Broadcom Reports on Dec. 9
  https://finance.yahoo.com/markets/stocks/articles/watch-broadcom-reports-dec-9-192102621.html
  > Broadcom (NASDAQ:AVGO) reports fourth-quarter results after the market closes on Dec. 9, and one of the most important things to watch will be news about its business with Alphabet (NASDAQ:GOOG) (NASDAQ:GOOGL). Broadcom stock fell more than 12% in a single day on Nov.
## BRK.B  (8 leads)
- Thu 03 Dec | Kotak Neo | Berkshire Hathaway Share Price Recovers From Early Losses in First Trading Session After Warren Buffett's Death
  https://www.kotakneo.com/news/global-markets/berkshire-hathaway-share-price-recovers-from-early-losses-in-first-trading-session-after-warren-buffetts-death/
  > Berkshire Hathaway Share Price Recovers From Early Losses in First Trading Session After Warren Buffett's Death The market reaction remained subdued as Berkshire had completed its leadership transition before Buffett's death.
- Thu 03 Dec | timesdaily.com | Buffett's death not expected to lead to Berkshire Hathaway changes
  https://www.timesdaily.com/news/buffetts-death-not-expected-to-lead-to-berkshire-hathaway-changes/article_1e3e272f-e034-487c-b42e-6a09f4e1970d.html
  > — Very little is expected to change at Berkshire Hathaway following the death of billionaire Warren Buffett, who built the conglomerate through dozens of acquisitions and investments over six decades leading the company. Submitting this form below will send a message to your email with a link to change your password.
- Thu 03 Dec | Around Prague | Warren Buffett Dies at 96: What Happens to Berkshire Hathaway Now
  https://aroundprague.cz/en/news/us/warren-buffett-dies-at-96-what-happens-to-berkshire-hathaway-now
  (page: did not load (403))
## WMT  (8 leads)
- Thu 03 Dec | AD HOC NEWS | Walmart stock slips 1.07% to EUR 116.76 before Xetra
  https://www.ad-hoc-news.de/boerse/news/vorboerse/walmart-stock-slips-1-07-to-eur-116-76-before-xetra/70601288
  > Walmart stock traded at EUR 116.76 on Lang & Schwarz at 08:27 CET on Thursday, December 3, 2026, 1.07% below the Xetra close of EUR 118.02 on Wednesday, December 2, 2026. Walmart operates stores, membership clubs and e-commerce businesses across several markets.
- Thu 03 Dec | Investing.com | Walmart-owned Flipkart appoints Rohit Bhagat as group CEO and executive chair
  https://www.investing.com/news/stock-market-news/walmartowned-flipkart-appoints-rohit-bhagat-as-group-ceo-and-executive-chair-93CH-5063319
  (page: did not load (403))
- Thu 03 Dec | The Times of India | Walmart names Rohit Bhagat as Flipkart executive chair, CEO
  https://timesofindia.indiatimes.com/business/india-business/walmart-names-rohit-bhagat-as-flipkart-executive-chair-ceo/articleshow/136401922.cms
  > has named financial services veteran and PhonePe chairman Rohit Bhagat as its executive chair and group CEO, a little over a week after announcing the abrupt departure of longstanding chief executive Kalyan Krishnamurthy amid differences with its US parent over listing plans and financial priorities.
## V  (8 leads)
- Wed 02 Dec | MarketBeat | Visa (NYSE:V) Stock Price Up 1.9% - Still a Buy?
  https://www.marketbeat.com/instant-alerts/price-visa-nyse-v-stock-price-up-19-still-a-buy-2026-12-02/
  > Visa (NYSE:V) Stock Price Up 1.9% - Still a Buy? - Visa shares rose 1.9% to about $433.10, while trading volume was 24% below its average. Analysts remain broadly bullish, with a consensus “Buy” rating and a $444.60 price target.
- Wed 02 Dec | Investing.com Canada | Form 4 Visa Inc: Julie B. Rottenberg (GENERAL COUNSEL) For: 30 November
  https://ca.investing.com/news/stock-market-news/form-4-visa-inc-julie-b-rottenberg-general-counsel-for-30-november-93CH-4991757
  (page: did not load (403))
- Wed 02 Dec | MarketBeat | Visa (NYSE:V) CEO Sells $2,517,437.50 in Stock
  https://www.marketbeat.com/instant-alerts/insider-visa-nyse-v-ceo-sells-251743750-in-stock-2026-12-02/
  > Visa (NYSE:V) CEO Sells $2,517,437.50 in Stock - Visa CEO Ryan McInerney sold 5,875 shares for $2.52 million at an average price of $428.50, under a pre-arranged Rule 10b5-1 plan. He retained 40,348 shares after the sale. - Visa shares rose 1.9% to $433.10 in Wednesday trading.
## ORCL  (8 leads)
- Thu 03 Dec | FinanceFeeds | Oracle Stock $107.19: Street Sees $241 Before Q2 Results
  https://financefeeds.com/oracle-orcl-stock-107-thursday-before-fiscal-q2-results-date-bull-114-bear-99/
  > - Latest close: $107.19 on Wednesday 2 December, down $2.04 or 1.87 percent; range $104.28-$108.60 on volume of 24.3 million shares (Yahoo Finance). - After hours: $106.20 at 7:59 p.m.
- Thu 03 Dec | Wisevoter | Ellison Pledges Oracle Shares Worth $45 Billion
  https://wisevoter.com/world/us/2026/12/03/larry-ellison-pledges-oracle-shares-collateral
  > Ellison Pledges Oracle Shares Worth $45 Billion Oracle's founder has pledged about 36% of his holdings as collateral for personal term loans, according to a September proxy filing. 3, 2026 in Corporate Finance by Wisevoter Finance Desk
- Thu 03 Dec | The Times of India | Larry Ellison has pledged hundreds of millions of Oracle shares to raise cash; strategy that wealth plann
  https://timesofindia.indiatimes.com/technology/tech-news/larry-ellison-has-pledged-hundreds-of-millions-of-oracle-shares-to-raise-cash-strategy-that-wealth-planners-call-buy-borrow-die-and-oracles-board-says-is-/articleshow/1364
  > Larry Ellison has pledged 413 million Oracle shares worth around $45 billion. The company’s co-founder and executive chairman put up the shares to secure personal debt, according to Oracle’s September 2026 proxy filing. That was up from 346 million shares a year earlier and represented about 36% of his roughly 1.16 billion Oracle shares.
## COST  (8 leads)
- Thu 03 Dec | MarketBeat | Costco Wholesale (COST) Projected to Post Earnings on Thursday
  https://www.marketbeat.com/instant-alerts/upcoming-costco-wholesale-cost-projected-to-post-earnings-on-thursday-2026-12-03/
  > Costco Wholesale (COST) Projected to Post Earnings on Thursday - Costco is expected to report Q1 fiscal 2027 results after market close on December 10; analysts forecast $4.92 in EPS and $74.45 billion in revenue. - Recent trading signals include November net sales of $26.45 billion, up 11.9% year over year.
- Wed 02 Dec | MarketBeat | Costco Wholesale (NASDAQ:COST) Shares Climb 1.2% - Here's Why
  https://www.marketbeat.com/instant-alerts/price-costco-wholesale-nasdaq-cost-shares-climb-12-heres-why-2026-12-02/
  > Costco Wholesale (NASDAQ:COST) Shares Climb 1.2% - Here's Why - Costco shares rose 1.2% Wednesday, closing at $1,090.29, with trading volume slightly above its average. - Investors are watching the company’s December 10 earnings report; some analysts see potential for another consensus-beating quarter, while Costco’s high valuation may heighten sensitivity to disappointing results. [Figures on the page: unaudited or preliminary; one quarter. Check which one each figure is.]
- Wed 02 Dec | Pluang | Costco reports November net sales rose 11.9% ye...
  https://pluang.com/en/news-feed/costco-laporkan-penjualan-november-naik-119-persen
  (page: did not load (403))
## NFLX  (8 leads)
- Thu 03 Dec | TIKR.com | Trump Says Legislation to Bring Back Film Production Is “Moving Along Quickly.” Netflix Just Bought an LA Lot
  https://www.tikr.com/blog/netflix-radford-studio-center-trump-film-production-legislation?ref=yahoofinance&tlnk=yf-261203-vcwjm44x
  > - Netflix (NFLX) bought the Radford Studio Center lot in Los Angeles for $380 million, days before President Trump said legislation to bring film and TV production back to the US is moving quickly.
- Thu 03 Dec | Nasdaq | Is Netflix Stock a Buy With Disney Closing In on Its Market Value?
  https://www.nasdaq.com/articles/netflix-stock-buy-disney-closing-its-market-value
  (page: did not load (403))
- Thu 03 Dec | Pluang | Netflix's falling shares have narrowed its valu...
  https://pluang.com/en/news-feed/pertumbuhan-netflix-melambat-saat-disney-mendekati-nilai-pasar
  (page: did not load (403))
## INTC  (8 leads)
- Thu 03 Dec | Investing.com Nigeria | Why is Intel stock sliding today? By Investing.com
  https://ng.investing.com/news/stock-market-news/why-is-intel-stock-sliding-today-93CH-2838908
  (page: did not load (403))
- Thu 03 Dec | The Motley Fool | Is Intel Stock a Buy After It Said Its Data Center Chip Shortage Will Last Into 2027?
  https://www.fool.com/investing/2026/12/02/is-intel-stock-a-buy-after-it-said-its-data-center-chip-shortage-will-last-into-2027/
  > By Daniel Sparks – - Intel's CFO said the company can't meet all its data center chip demand in 2027. - Most of Intel's recent server revenue growth came from selling pricier chips, not more of them. - Even at under half its June record, Intel stock isn't cheap. [Figures on the page: first half; one quarter. Check which one each figure is.]
- Thu 03 Dec | Gotrade | Intel Stock (INTC) Falls 3.3% as Chip Stocks Slide (Dec 2)
  https://www.heygotrade.com/en/news/intel-intc-stock-news-december-3-2026/
  > AI-powered contentSome parts of this article are powered by AI. - Intel (INTC) closed at $60.50 on December 2, 2026, down 3.26% in the US session. - Financial media tied the drop to a chip sector pullback, with Nvidia down 3.16%.
- Thu 03 Dec | Stocktwits | Tesla Reportedly Axes Car Chip Over Memory Snag And Eyes Intel Backup — BofA Sees 20% SpaceX Deal Premium
  https://stocktwits.com/news-articles/markets/equity/tesla-reportedly-axes-car-chip-memory-snag-intel-backup-bofa-spacex-deal-premium/cN55anSR9qJ
  > Tesla (TSLA) reportedly dropped its AI4.5 car chip and is weighing whether chips built for robots and data centers can power its vehicles without cutting driving range. Tesla has also apparently discussed having Intel make future chips if Terafab, its factory project with SpaceX, falls behind. [Figures on the page: standalone; one quarter. Check which one each figure is.]
- Thu 03 Dec | TIKR.com | Scott Galloway: “Nvidia Has Been Nationalized.” Trump’s Team Now Weighs a Stake, and Intel Shows What Comes Next
  https://www.tikr.com/blog/scott-galloway-nvidia-has-been-nationalized-trumps-team-now-weighs-a-stake-and-intel-shows-what-comes-next
- Wed 02 Dec | TIKR.com | Plot Twist: Tesla Weighs Intel to Make Its AI Chips as Musk’s Terafab Slips
  https://www.tikr.com/blog/plot-twist-tesla-weighs-intel-to-make-its-ai-chips-as-musks-terafab-slips?ref=tikrblog
- Wed 02 Dec | MarketBeat | Intel (NASDAQ:INTC) Stock Falls 3.3% - Should You Sell?
  https://www.marketbeat.com/instant-alerts/price-intel-nasdaq-intc-stock-falls-33-should-you-sell-2026-12-02/
- Wed 02 Dec | Barchart.com | INTC Stock Could Win as Tesla Reportedly Looks to Intel for AI Chip Help
  https://www.barchart.com/story/news/9109362/intc-stock-could-win-as-tesla-reportedly-looks-to-intel-for-ai-chip-help
## LLY  (8 leads)
- Thu 03 Dec | Fierce Biotech | Illumina nabs FDA green light for companion diagnostic to Eli Lilly's Retevmo
  https://www.fiercebiotech.com/medtech/illumina-nabs-fda-green-light-companion-diagnostic-eli-lillys-retevmo
  > Illumina has been handed an FDA approval for its TruSight Oncology Comprehensive technology as a companion diagnostic for Eli Lilly's cancer drug Retevmo. The genomic profiling IVD kit is designed to seek out patients with thyroid and medullary thyroid cancer with rearranged during transfection (RET) alterations who may benefit from treatment with Retevmo (selpercatinib).
- Wed 02 Dec | marketscreener.com | Eli Lilly Japan, Tanabe Mull Restriction on Mounjaro Supply Over Inappropriate Prescribing
  https://www.marketscreener.com/news/eli-lilly-japan-tanabe-mull-restriction-on-mounjaro-supply-over-inappropriate-prescribing-ce7851dcd08cff24
  (page: did not load (403))
- Wed 02 Dec | Indianapolis Business Journal | 2026 CEO of the Year & C-Suite Awards: David Ricks leads Eli Lilly and Co. through blockbuster growth
  https://www.ibj.com/articles/2026-ceo-of-the-year-c-suite-awards-david-ricks-leads-eli-lilly-and-co-through-blockbuster-growth
  (page read: it never names the company, so probably not about it: skip)
- Wed 02 Dec | scanx.trade | Eli Lilly Q2 EPS beats at $8.38, raises FY26 guidance
  https://scanx.trade/stock-market-news/investment-ideas/eli-lilly-q2-earnings-preview-analysts-project-6-58-eps/47397009
  > Eli Lilly Q2 EPS beats at $8.38, raises FY26 guidance Eli Lilly delivered strong Q2 results with EPS of $8.38 and revenue of $22.97 billion, driven by $14.9 billion in Mounjaro and Zepbound sales. The company raised its FY26 revenue guidance to $85-87 billion, despite a 13% drop in realized prices offsetting 60% volume growth.
- Wed 02 Dec | TIKR.com | AI Means Big Pharma’s Assets “Will Be Obsolete,” Leopold Aschenbrenner Predicts. Eli Lilly’s Numbers Beg to Differ
  https://www.tikr.com/blog/ai-means-big-pharmas-assets-will-be-obsolete-leopold-aschenbrenner-predicts-eli-lillys-numbers-beg-to-differ
- Wed 02 Dec | NAVLIN DAILY | Lilly, Biolojic, Announce $1B Antibody Collaboration
  https://www.navlindaily.com/article/32794/lilly-biolojic-announce-1b-antibody-collaboration
- Wed 02 Dec | StreetInsider | Eli Lilly stock climbs on UBS target raise and pipeline news
  https://www.streetinsider.com/Investing/Eli+Lilly+stock+climbs+on+UBS+target+raise+and+pipeline+news/27425930.html
- Wed 02 Dec | CNBC | Final Trades: Celestica, Charles Schwab, Thermo Fisher and Eli Lilly
  https://www.cnbc.com/video/2026/12/02/final-trades-celestica-charles-schwab-thermo-fisher-and-eli-lilly.html
Read 78 lead pages for you (logged in the research log); open a page only where the excerpt is not enough.
- No leads: PHDC, ALCN, EFIH, EFID.
