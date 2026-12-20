# Desk brief, Sunday, December 20, 2026

Built by run_data.py. Work for the run, not for publication.

## Steps
- **intraday**: FAILED in 420s (GitHub Actions). STOPPED after 420s
    STOPPED after 420s
- **rates**: ok in 1s (GitHub Actions). Rates: VIX to 2026-12-18 (17.39); Treasury yields to 2026-12-18 (10-year 4.98%).
- **valuation**: FAILED in 240s (GitHub Actions). STOPPED after 240s
    STOPPED after 240s
- **movers**: ok in 134s (GitHub Actions). Market values: 21 of 39 updated
- **calendar**: ok in 0s (GitHub Actions). 2027-03-04 ETEL results  2026-12-31
- **indicators**: ok in 0s (GitHub Actions). indicators: 49 series; EGX30 down, RSI 44.3
- **fairvalue**: ok in 1s (GitHub Actions). fair value: 54 stocks, k 17.2%, median P/E 9.0; cheapest AMOC +104%, MASR +90%, ORWE +76%; dearest MOIN -62%, BTFH -64%, ARAB -76%
- **views**: ok in 0s (GitHub Actions). Views: nothing to change.
- **results**: ok in 56s (GitHub Actions). 
- **news**: ok in 113s (GitHub Actions). 
- **leads**: ok in 197s (GitHub Actions). 
- **sources**: english.mubasher.info: 4 failed, 0 needed a retry (fetch_movers.py); query2.finance.yahoo.com: 2 failed, 0 needed a retry (fetch_intraday.py); api.nasdaq.com: 29 failed, 0 needed a retry (fetch_intraday.py, fetch_valuation.py, fetch_movers.py); data.sec.gov: 7 failed, 0 needed a retry (results_due.py); news.google.com: 0 failed, 6 needed a retry.

## Since the last desk (2026-12-19, closes as of 2026-12-18)
- EGX sessions to cover: none.
- News leads reach back 3 days. Write the sections, stories and stock news across every session since the last desk, not only the latest one; the movers of the sessions in between are under "missed" below.

## What moved (latest close against the one before)
- EGX30 50,029.40 (+2.09%); EGX70 EWI 15,981.20 (-1.12%); USD/EGP 54.22 (+0.14%); Gold 21K 5,790.00 (-0.34%); Brent 90.02 (+0.40%); S&P 500 7,301.33 (+1.46%); Nasdaq 24,888.18 (+1.92%); Bitcoin 46,560.00 (-0.90%)
- Desk stocks that moved 3% or more (each needs its leads opened and a stock line in the research log): FWRY +4.9%, TSLA +4.6%, ETEL +4.0%, EFID +3.3%, TMGH +3.1%, COMI +3.1%.
- Trend and momentum worth a mention (description only, never a reason on its own):
    - AMOC: No clear trend: 18.0% below its 50-day average and 5.7% above the 200-day; RSI 25, washed out: below 30.
    - CLHO: In a downtrend: below its 50-day average, which is below the 200-day; RSI 26, washed out: below 30.
    - EGAL: Turning down: below both its 50-day average (11.6% under) and its 200-day (11.1% under), though the 50-day is still above the 200-day; RSI 25, washed out: below 30.
    - JUFO: In a downtrend: below its 50-day average, which is below the 200-day; RSI 26, washed out: below 30; the 50-day average crossed below the 200-day 9 sessions ago; momentum turned down 2 sessions ago (MACD crossed its signal line).
    - AMZN: In an uptrend: above its 50-day average, which is above the 200-day; RSI 57, neither stretched nor washed out; momentum turned up today (MACD crossed its signal line).
    - GOOGL: In a downtrend: below its 50-day average, which is below the 200-day; RSI 49, neither stretched nor washed out; momentum turned up today (MACD crossed its signal line).

## Movers that still need a reason (top five each way, 5% or more)
- EGX LKGP (The Holding Company for Financial Investment - The Lakah Group) -7.2%; US LEN (Lennar) -5.5% on 2026-12-17 (missed: set us/missed/t=LEN/why, source, url)

Leads for them (open before using; never guess a reason):
```
EGX: Mubasher's list failed (HTTP Error 401: Unauthorized); reading the session from TradingView
EGX: 2026-12-17 (TradingView's previous closes, read during the next session; Mubasher's list refused), 191 stocks
EGX week and month: EGX stocks trading at least EGP 1m a day on average (199)
US: 2026-12-18, 844 companies
US week and month: US companies worth $10bn or more (844)
EGX30 heatmap: 2026-12-17, 31 members
US heatmap: 2026-12-18, 100 members
Market values: 21 of 39 updated

# EGX 2026-12-17
## RUBX +60.7%  Rubex International for Plastic & Acrylic Manufacturing
- no headlines found
## EASB +19.4%  Egyptian Arabian Company for Securities Brokerage EAC
- no headlines found
## TWSA +9.7%  Tawasoa Factoring
- no headlines found
## FWRY +4.9%  Fawry For Banking Technology And Electronic Payment
- no headlines found
## PRMH +4.8%  Prime Holding
- no headlines found
## LKGP -7.2%  The Holding Company for Financial Investment - The Lakah Group
- no headlines found
## RREI -6.5%  Arab Real Estate Investment
- no headlines found
## LCSW -5.7%  Lecico Egypt
- Fri 18 Dec | آراب فاينانس | Lecico’s consolidated profits soar 144% YoY in H1 2024
  https://www.arabfinance.com/en/news/17432
## NHPS -5.0%  National Housing for Professional Syndicates
- no headlines found
## ADCI -4.7%  Arab Pharmaceuticals
- no headlines found

# US 2026-12-18
(then the movers of earlier sessions the desk did not cover: missed)
## QNT +16.2%  Quantinuum
- Sun 20 Dec | Yahoo Finance | Quantinuum (QNT) Suddenly Makes a Powerful Double-Digit Gain. Here’s What Happened
  https://finance.yahoo.com/markets/stocks/articles/quantinuum-qnt-suddenly-makes-powerful-000726562.html
- Sat 19 Dec | Pluang | Quantinuum’s Helios set an error-correction rec...
  https://pluang.com/en/news-feed/saham-quantinuum-di-atas-50-dolar-risiko-valuasi
- Sat 19 Dec | Yahoo Finance | Is Quantinuum a Buy at Over $50 a Share?
  https://finance.yahoo.com/markets/stocks/articles/quantinuum-buy-over-50-share-182502330.html
- Sat 19 Dec | Nasdaq | Is Quantinuum a Buy at Over $50 a Share?
  https://www.nasdaq.com/articles/quantinuum-buy-over-50-share
## ANT +12.8%  Anthropic, PBC
- Sun 20 Dec | Yahoo! Finance Canada | Anthropic, PBC (ANT.SW) Stock Price, News, Quote & History
  https://ca.finance.yahoo.com/quote/ANT.SW/
- Sat 19 Dec | Benzinga | Anthropic, PBC (ANT) Stock Price, Quote, News & History
  https://www.benzinga.com/quote/ANT
- Sat 19 Dec | Benzinga | Anthropic, Micron, Oracle and More: 5 Stocks Investors Couldn't Stop Buzzing About This Week - Micron Tec
  https://www.benzinga.com/markets/equities/26/12/64325795/anthropic-micron-oracle-and-more-5-stocks-investors-couldnt-stop-buzzing-about-this-week
- Sat 19 Dec | TradingView | Anthropic, Micron, Oracle and More: 5 Stocks Investors Couldn't Stop Buzzing About This Week
  https://www.tradingview.com/news/benzinga:3a7978fbc094b:0-anthropic-micron-oracle-and-more-5-stocks-investors-couldn-t-stop-buzzing-about-this-week/
## IONQ +11.1%  IonQ
- Sat 19 Dec | TIKR.com | Opinion: “The Quantum Computing Emperor Has No Clothes.” So Where Does That Leave IonQ and Rigetti?
  https://www.tikr.com/blog/opinion-the-quantum-computing-emperor-has-no-clothes-so-where-does-that-leave-ionq-and-rigetti
- Sat 19 Dec | AD HOC NEWS | IonQ Rides Quantum Sector Wave as Overseas Deals Pile Up
  https://www.ad-hoc-news.de/boerse/news/unternehmensnachrichten/ionq-rides-quantum-sector-wave-as-overseas-deals-pile-up/70688400
- Fri 18 Dec | MarketBeat | IonQ (NYSE:IONQ) Stock Price Up 11.4% - Should You Buy?
  https://www.marketbeat.com/instant-alerts/price-ionq-nyse-ionq-stock-price-up-114-should-you-buy-2026-12-18/
- Fri 18 Dec | Yahoo Finance | Why IonQ Quantum Stock Popped Today
  https://finance.yahoo.com/markets/stocks/articles/why-ionq-quantum-stock-popped-213906974.html
## RBRK +9.7%  Rubrik
- Sun 20 Dec | Yahoo! Finance Canada | Rubrik (RBRK) Stock May Be Near Fair Value As Cybersecurity Demand Lifts
  https://ca.finance.yahoo.com/news/rubrik-rbrk-stock-may-near-061213524.html
- Sat 19 Dec | Yahoo! Finance Canada | Rubrik, Inc. (RBRK) Latest Stock News & Headlines - Yahoo Finance
  https://ca.finance.yahoo.com/quote/RBRK/news/
- Sat 19 Dec | Yahoo Finance | Rubrik (RBRK) Launched Rubrik Virtual Vault For Software Defined Environments
  https://finance.yahoo.com/technology/articles/rubrik-rbrk-launched-rubrik-virtual-210720312.html
- Sat 19 Dec | Simply Wall St | Rubrik (RBRK) Stock Looks Reasonably Priced On Future Cash Flow
  https://simplywall.st/stocks/us/software/nyse-rbrk/rubrik/news/rubrik-rbrk-stock-looks-reasonably-priced-on-future-cash-flo
## APP +9.2%  AppLovin
- Sat 19 Dec | Benzinga | AppLovin Stock Nears Golden Cross Despite Warning From Analyst Who Flagged Nvidia Risk
  https://www.benzinga.com/markets/equities/26/12/64326205/applovin-stock-nears-golden-cross-despite-warning-from-analyst-who-flagged-nvidia-risk
- Sat 19 Dec | TIKR.com | AppLovin Has Stung Shareholders for a Year: Why Evercore ISI Sees 22% Upside
  https://www.tikr.com/blog/applovin-has-stung-shareholders-for-a-year-why-evercore-isi-sees-22-upside
- Sat 19 Dec | AD HOC NEWS | AppLovin stock: Binding USD 1.5 billion Criteo bid targets EU growth
  https://www.ad-hoc-news.de/boerse/news/corporate-news/applovin-stock-binding-usd-1-5-billion-criteo-bid-targets-eu-growth/70688714
- Sat 19 Dec | Quantisnow | S&P 500 wins a third day as AppLovin and comm stocks run and MU slips
  https://www.quantisnow.com/reports/2026-12-18/post-market
## WSO.B -8.9%  Watsco
- Sat 19 Dec | scanx.trade | Morgan Stanley raises Watsco price target to $340, keeps equal-weight
  https://scanx.trade/stock-market-news/companies/morgan-stanley-raises-watsco-price-target-340-keeps-equal-weight/56393706
- Fri 18 Dec | Webull | Executive VP of Planning & Strategy Barry Logan Sold A Bunch Of Shares In Watsco
  https://www.webull.com/news/16108457909109760
- Thu 17 Dec | GuruFocus | Watsco (WSO) Stock: A Hidden Value Trap? Unpacking the Risks and Rewards
  https://www.gurufocus.com/news/9262737/watsco-wso-stock-a-hidden-value-trap-unpacking-the-risks-and-rewards
- Thu 17 Dec | scanx.trade | Morgan Stanley raises Watsco price target to $405
  https://scanx.trade/stock-market-news/investment-ideas/morgan-stanley-raises-watsco-price-target-to-405/45252376
## NKE -6.6%  NIKE
- Sat 19 Dec | Seeking Alpha | Staying Away From NIKE Is The Best Thing You Can Do Now
  https://seekingalpha.com/article/4979174-staying-away-from-nike-is-the-best-thing-you-can-do-now
- Fri 18 Dec | The Motley Fool | NIKE (NKE) Q2 2027 Earnings Call Transcript
  https://www.fool.com/earnings/call-transcripts/2026/12/18/nike-nke-q2-2027-earnings-call-transcript/
## MU -6.2%  Micron Technology
- Sun 20 Dec | Livemint | US markets news: Micron posts stellar earnings - yet shares fall post results - Why are investors dumping AI chip stock?
  https://www.livemint.com/market/stock-market-news/us-markets-news-micron-posts-stellar-earnings-yet-shares-fall-post-results-why-are-investors-dumping-ai-chip-stock-11797742852684.html
- Sun 20 Dec | TIKR.com | Opinion: 2027 “Could Be a Bit of a Reckoning” for AI Chips, per Dan Nathan. Micron’s Growth Estimates Are Exposed
  https://www.tikr.com/blog/opinion-2027-could-be-a-bit-of-a-reckoning-for-ai-chips-per-dan-nathan-microns-growth-estimates-are-exposed
- Sat 19 Dec | TIKR.com | Chipmakers Are “Basically Buying Ahead” on HBM Memory, per Elad Gil. Micron’s $172 Billion Order Book Shows It
  https://www.tikr.com/blog/chipmakers-are-basically-buying-ahead-on-hbm-memory-per-elad-gil-microns-172-billion-order-book-shows-it
- Sat 19 Dec | The Motley Fool | Is Sandisk Stock a Buy After What Micron Just Said About the Flash Market?
  https://www.fool.com/investing/2026/12/19/is-sandisk-stock-a-buy-after-what-micron-just-said-about-the-flash-market/
## LEN.B -4.8%  Lennar
- Sun 20 Dec | JournalArta | Builder confidence hits 24 as Lennar’s shrinking margins challenge housing stock valuations
  https://journalarta.com/en/2026/12/20/builder-confidence-hits-24-as-lennars-shrinking-margins-challenge-housing-stock-valuations/
- Sat 19 Dec | WSJ | Lennar Fourth-Quarter Profit, Revenue Fall on Weak Housing Market
  https://www.wsj.com/business/earnings/lennar-fourth-quarter-profit-revenue-fall-on-weak-housing-market-091c5d39
- Fri 18 Dec | PR Newswire | Robbins LLP Urges LEN Stockholders to Contact the Firm for Information About the Lennar Corporation Class Action Lawsuit
  https://www.prnewswire.com/news-releases/robbins-llp-urges-len-stockholders-to-contact-the-firm-for-information-about-the-lennar-corporation-class-action-lawsuit-302972027.html
- Fri 18 Dec | Barron's | Berkshire Is Losing on Its Lennar Investment. What It Might Do Next.
  https://www.barrons.com/articles/berkshire-hathaway-stock-lennar-2d4df87b
## TWLO -4.7%  Twilio
- Sun 20 Dec | Simply Wall St | What Twilio (TWLO) Holders Got Right
  https://simplywall.st/stocks/us/software/nyse-twlo/twilio/news/what-twilio-twlo-holders-got-right
- Sat 19 Dec | Investing.com India | Form 4 Twilio Inc: Andrew Stafman (Director) For: 15 December By Investing.com
  https://in.investing.com/news/stock-market-news/form-4-twilio-inc-andrew-stafman-director-for-15-december-93CH-5766560
- Sat 19 Dec | The National Law Review | Bronstein, Gewirtz & Grossman, LLC Is Investigating Twilio Inc. (TWLO) And Encourages Investors to Connect
  https://natlawreview.com/press-releases/bronstein-gewirtz-grossman-llc-investigating-twilio-inc-twlo-and-0
- Fri 18 Dec | GuruFocus | Twilio (TWLO) Falls 4.7%, GF Value Says Overvalued
  https://www.gurufocus.com/news/9264841/twilio-twlo-falls-47-gf-value-says-overvalued
## LEN -5.5%  Lennar  (missed session 2026-12-17)
- Sun 20 Dec | JournalArta | Builder confidence hits 24 as Lennar’s shrinking margins challenge housing stock valuations
  https://journalarta.com/en/2026/12/20/builder-confidence-hits-24-as-lennars-shrinking-margins-challenge-housing-stock-valuations/
  > Builder confidence hits 24 as Lennar’s shrinking margins challenge housing stock valuations Builder confidence has fallen to its lowest level since April 2012, while Lennar’s forecasts show how incentives and land costs could constrain profits.
- Sat 19 Dec | WSJ | Lennar Fourth-Quarter Profit, Revenue Fall on Weak Housing Market
  https://www.wsj.com/business/earnings/lennar-fourth-quarter-profit-revenue-fall-on-weak-housing-market-091c5d39
  (page: did not load (401))
- Fri 18 Dec | PR Newswire | Robbins LLP Urges LEN Stockholders to Contact the Firm for Information About the Lennar Corporation Class Action Lawsuit
  https://www.prnewswire.com/news-releases/robbins-llp-urges-len-stockholders-to-contact-the-firm-for-information-about-the-lennar-corporation-class-action-lawsuit-302972027.html
  (page: did not load (403))
- Fri 18 Dec | Barron's | Berkshire Is Losing on Its Lennar Investment. What It Might Do Next.
  https://www.barrons.com/articles/berkshire-hathaway-stock-lennar-2d4df87b
  (page: did not load (401))
```

## Results to record (results_due.py)
- No new results waiting: every desk stock that reported in the period is recorded.
- lastResults written but set_results.py not run, so the P/E is still on the old quarter: TMGH, PHDC, SWDY, FWRY, HRHO, JUFO, ALCN, MFPC, EAST, EFIH, AMOC, SKPC, EFID.
- Already recorded: AVGO, ORCL, COST, COMI, ABUK, ETEL, ORAS, CLHO, EMFD, BQDC, EGAL.

## Coming up (seven days)
- 2026-12-21 AVGO dividend

## Views
    Views: nothing to change.

## Fair value
- Changed since the last run: EMFD +41% -> +41% (medium -> high). Dropped out: MHOT.
- Figures to check before trusting (a P/E under 3 or upside above 80%): AMOC (P/E 3.9, +104%), MASR (P/E 4.5, +90%).
- Notes more than a month old: MASR, EXPA, MFPC, ORHD, EGAL, ABUK, COMI, PHDC, FWRY, ALCN, SWDY, EFIH, BTFH, CLHO, RMDA, JUFO, TMGH, ETEL, HRHO, CANA, MOIN.
- In the ten cheapest or dearest with no note: ORWE, EMFD, ENGC, MCQE, PRDC, MTIE, ZMID, AMIA, VALU, ARAB.

## Due today
- Light run (no session since Saturday's desk): carry both sections over, update only news, the week ahead and views due; no movers' reasons; side sessions only if there is work for them.
- Sunday: write the desk's note for two more stocks (9 still without one; next: JPM, BRK.B), and read the whole fair-value table for figures that cannot be right.

## News leads by stock (stock_news.py; all leads for stocks that moved 2% or more, three for the rest)
News leads for the last 3 days, 2026-12-20. Open each story before using it.
## COMI  (8 leads)
- Sun 20 Dec | جريدة البورصة | “التجاري الدولي – مصر” يحافظ على لقب “بنك العام” بمؤشر “بزنس نيوز”
  https://alborsaanews.com/2026/12/20/2014624
  > أعلنت مؤسسة “بزنس نيوز” نتائج النسخة الخامسة عشرة من مؤشرها لقياس أداء البنوك في مصر، إذ حصل البنك التجاري الدولي – مصر، على لقب “بنك العام” للعام الثاني على التوالي، فيما تصدر بنك التعمير والإسكان مؤشر البنوك الأكثر كفاءة، وبنك قناة السويس مؤشر البنوك الأسرع نموًا للعام الثاني على التوالي.
- Sun 20 Dec | ar.mqalat.nl | أكبر 10 شركات مصرية 2026.. 1.76 تريليون جنيه والتجاري الدولي يتصدر
  https://ar.mqalat.nl/101991/
  (page: did not load (403))
- Sat 19 Dec | mof.gov.eg | لأول مرة بنك الاستثمار القومي يعقد اتفاقية مع التجاري الدولي لبيع وإعادة شراء السندات الحكومية
  https://mof.gov.eg/ar/media/press-releases/5fdff45d7bfc600007cbcaf5
  > لأول مرة بنك الاستثمار القومي يعقد اتفاقية مع التجاري الدولي لبيع وإعادة شراء السندات الحكومية
- Sat 19 Dec | تليجراف مصر | شهادات ادخار البنك التجاري الدولي 2026.. عائد يصل إلى 40% وطرق الصرف
  https://www.egypttelegraph.com/news/306933
  > يطرح البنك التجاري الدولي مصر (CIB) مجموعة متنوعة من شهادات الادخار لمدة 3 سنوات، بعوائد ثابتة ومتغيرة، مع إتاحة خيارات متعددة لصرف العائد تشمل الصرف المقدم والشهري واليومي، بما يناسب احتياجات العملاء المختلفة، ويبدأ الحد الأدنى لشراء بعض الشهادات من ألف جنيه.
- Sat 19 Dec | www.mltzm.com | شهادات الادخار في البنك التجاري الدولي CIB بعائد 40% تعرف على التفاصيل الآن
  https://www.mltzm.com/26004
- Sat 19 Dec | الأسبوع | بعائد 40% مقدمًا.. تفاصيل شهادات الادخار في البنك التجاري الدولي CIB
  https://www.elaosboa.com/3060335/
- Sat 19 Dec | الجريدة العقارية | شهادات ادخار البنك التجاري الدولي CIB الجديدة 2026.. عائد يصل إلى 40% مقدمًا لمدة 3 سنوات (تفاصيل)
  https://www.aleqaria.com.eg/post/details/362609/شهادات-ادخار-البنك-التجاري-الدولي-cib-الجديدة-2026..-عائد-يصل-إلى-40-مقدمًا-لمدة-3-سنوات-تفاصيل
- Sat 19 Dec | مستقبل وطن نيوز | شهادات ادخار البنك التجاري الدولي CIB بعد قرار المركزي.. فوائد تصل إلى 40%
  https://www.mwatan.news/1047973
## TMGH  (8 leads)
- Sun 20 Dec | آراب فاينانس | هشام طلعت مصطفى: 240 مليار جنيه استثمارات مدينة نور خلال 4 سنوات
  https://www.arabfinance.com/ar/news/newdetails/هشام-طلعت-مصطفى-240-مليار-جنيه-استثمارات-مدينة-نور-خلال-4-سنوات
  (page: only 15 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Sun 20 Dec | waya.media | «طلعت مصطفى» تفتتح مدينة «نور» بشرق القاهرة على مساحة 5 آلاف فدان بالشراكة مع الدولة
  https://waya.media/arabi/طلعت-مصطفى-تفتتح-مدينة-نور-بشرق-ال/
  (page: only 8 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Sun 20 Dec | جريدة المطور | أبرز تصريحات هشام طلعت مصطفى عن مدينة «نور» ومكاسب الحكومة من الشراكة مع المجموعة في مدينتي والرحاب
  https://almotawwer.com/top-article/338268/
  > بين قيمة تعاقدية بلغت 74 مليار جنيه، وتقييم حالي لحصة الدولة يصل إلى نحو 300 مليار جنيه، وتوقعات بارتفاعها إلى 700 مليار جنيه مستقبلًا، تكشف تجربة مدينة نور عن الأبعاد الاقتصادية للشراكة بين الحكومة والقطاع الخاص في تطوير الأصول العقارية وتعظيم عوائدها.
- Sun 20 Dec | Billionaires.Africa | Egyptian billionaire Hisham Talaat Moustafa opens $4.5 billion city east of Cairo
  https://www.billionaires.africa/2026/12/20/egyptian-billionaire-hisham-talaat-moustafa-opens-4-5-billion-city-east-of-cairo/
  > Egyptian property tycoon Hisham Talaat Moustafa's Talaat Moustafa Group Holding has invested about EGP240 billion ($4.5 billion) in Noor, its new city east of Cairo, over four years, he said as Prime Minister Mostafa Madbouly formally opened the project.
- Sat 19 Dec | Pioneers Misr | هشام طلعت مصطفى يطالب بالتمييز بين المطورين العقاريين الملتزمين وغير الملتزمين
  https://pioneersmisr.com/126047/
- Sat 19 Dec | Pioneers Misr | هشام طلعت مصطفى: العوائد الاقتصادية المتوقعة للدولة من مشروع «نور» قد تصل إلى 700 مليار جنيه
  https://pioneersmisr.com/126043/
- Sat 19 Dec | جريدة المطور | مجلس الوزراء يبرز تجربة «طلعت مصطفى».. الرحاب ومدينتي ونور نموذج ملهم للتنمية العمرانية المستدامة
  https://almotawwer.com/top-article/338255/
- Sat 19 Dec | صدى البلد | أحمد موسى: شراكة الحكومة مع هشام طلعت مصطفى تحقق عوائد للدولة يمكن توجيهها لخدمة المواطنين|فيديو
  https://www.elbalad.news/7223649
## ETEL  (4 leads)
- Sat 19 Dec | اليوم السابع | السويدي الأعلى تداولا بـ6 مليارات.. والمصرية للاتصالات سهمها زاد 8 جنيهات
  https://www.youm7.com/story/2026/12/19/السويدي-الأعلى-تداولا-بـ6-مليارات-والمصرية-للاتصالات-سهمها-زاد-8/7660124
  > تصدرت شركة السويدي إليكتريك قائمة الأسهم الأكثر تداولًا من حيث قيمة التداول بالسوق الرئيسي للبورصة المصرية، دون احتساب الصفقات، خلال جلسات الأسبوع الماضي، بعدما سجلت تداولات بقيمة 5.966 مليار جنيه، تمثل 18.8% من إجمالي قيم التداول للأسهم المدرجة بالقائمة، من خلال تداول 55.347 مليون ورقة مالية، وأغلق السهم عند مستوى 111 جنيهًا، متراجعًا بنسبة 2.63%.
- Fri 18 Dec | بوابة التكنولوجيا المالية | «المصرية للاتصالات» تمد التقديم لبرنامج احتضان الشركات التكنولوجية الناشئة حتى 30 ديسمبر
  https://www.fintechgate.net/260508
  > فرص للشراكة والتوسع مع «WE» «المصرية للاتصالات» تمد التقديم لبرنامج احتضان الشركات التكنولوجية الناشئة حتى 30 ديسمبر أعلنت الشركة المصرية للاتصالات «WE»، من خلال مبادرة «WE Innovate»، مد مهلة التقديم لبرنامج احتضان الشركات التكنولوجية الناشئة «WE Innovate STAR» لمدة أسبوعين إضافيين، لينتهي استقبال طلبات الالتحاق في 30 ديسمبر 2026، بدلًا من 16 ديسمبر الجاري.
- Thu 17 Dec | بوابة التكنولوجيا المالية | «المصرية للاتصالات» تتيح البنية التحتية للإنترنت فائق السرعة لـ1896 وحدة سكنية بالوادي الجديد
  https://www.fintechgate.net/260490
  > 722 عميلًا يستفيدون من المشروع «المصرية للاتصالات» تتيح البنية التحتية للإنترنت فائق السرعة لـ1896 وحدة سكنية بالوادي الجديد
- Thu 17 Dec | اليوم السابع | المصرية للاتصالات تنتهى من تحويل الشبكات النحاسية للألياف الضوئية بالوادى الجديد
  https://www.youm7.com/story/2026/12/17/المصرية-للاتصالات-تنتهى-من-تحويل-الشبكات-النحاسية-للألياف-الضوئية-بالوادى/7659262
  > انتهت الشركة المصرية للاتصالات من تنفيذ أعمال تحويل الشبكات النحاسية إلى شبكات الألياف الضوئية بمحافظة الوادي الجديد، لتصبح أول محافظة تستكمل هذه الأعمال ضمن المرحلة الأولى من المبادرة الرئاسية "حياة كريمة".
## SWDY  (8 leads)
- Sun 20 Dec | ar.mqalat.nl | صفقة بـ5.8 مليار جنيه.. إلكترا تتخارج جزئيًا من السويدي إليكتريك وتبيع 2.5%
  https://ar.mqalat.nl/102253/
  (page: did not load (403))
- Sun 20 Dec | جريدة المال | إلكترا إنفستمنت تبيع 53.48 مليون سهم في السويدي إليكتريك مقابل 5.76 مليار جنيه
  https://almalnews.com/2155082/إلكترا-إنفستمنت-تبيع-53-48-مليون-سهم/
  > أعلنت شركة السويدي إليكتريك تلقيها نموذج الإفصاح عن تعاملات المساهمين وأعضاء مجلس الإدارة والعاملين بالشركة والأطراف المرتبطة، والذي كشف عن بيع شركة ELECTRA INVESTMENT HOLDING RSC LTD عدد 53.48 مليون سهم من أسهم الشركة.
- Sun 20 Dec | www.mltzm.com | إلكترا إنفستمنت تطرح 53.5 مليون سهم من السويدي إليكتريك مقابل 5.76 مليار جنيه
  https://www.mltzm.com/26214
  > إلكترا إنفستمنت تطرح 53.5 مليون سهم من السويدي إليكتريك مقابل 5.76 مليار جنيه نفذت شركة إلكترا إنفستمنت هولدنج (ELECTRA INVESTMENT HOLDING RSC LTD) صفقة بيع أسهم لشركة السويدي إليكتريك في البورصة المصرية. تم بيع 53.48 مليون سهم بقيمة إجمالية بلغت 5.76 مليار جنيه، مع متوسط سعر للسهم قدره 107.71 جنيه. [Figures on the page: standalone; consolidated; nine months; first half; attributable to shareholders. Check which one each figure is.]
## ORAS  (2 leads)
- Fri 18 Dec | PropNewsTime | Egypt inaugurates landmark cardiac hospital built by Orascom Construction
  https://propnewstime.com/latestnewsstories/NDMxNDM=/egypt-inaugurates-landmark-cardiac-hospital-built-by-orascom-construction
  (page: did not load (403))
- Thu 17 Dec | آراب فاينانس | نجيب ساويرس ينقل كامل حصته في أوراسكوم كونستراكشون إلى ناصف ساويرس
  https://www.arabfinance.com/ar/news/newdetails/نجيب-ساويرس-ينقل-كامل-حصته-في-أوراسكوم-كونستراكشون-إلى-ناصف-ساويرس
  (page: only 14 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## FWRY  (3 leads)
- Sat 19 Dec | مباشر | فوري لتكنولوجيا البنوك والمدفوعات الالكترونية ش.م.م (FWRY) - الصفقات | مباشر
  https://www.mubasher.info/markets/EGX/stocks/FWRY/time-and-sales
  (page: only 7 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Fri 18 Dec | Vietnam.vn | فعّل الاتحاد الأوروبي رسمياً حزمة العقوبات الثانية والعشرين، مما أثار رد فعل فوري من روسيا.
  https://www.vietnam.vn/ar/eu-chinh-thuc-kich-hoat-goi-trung-phat-thu-22-nga-lap-tuc-phan-ung
  (page read: it never names the company, so probably not about it: skip)
- Thu 17 Dec | مقالات نيوز - | تراجع 38 سهما من أسهم الشورت سيلينج في أول يوم وفوري تتصدر الرابحين بـ 4.92%
  https://ar.mqalat.nl/92763/
  (page: did not load (403))
## HRHO  (8 leads)
- Sun 20 Dec | جريدة المال | بنك saib يصدر سندات بقيمة 5 مليارات جنيه بالتعاون مع إي إف چي هيرميس
  https://almalnews.com/2155060/بنك-saib-يصدر-سندات-بقيمة-5-مليارات/
  > نجح بنك saib في إتمام الإصدار الأول لسندات بقيمة 5 مليارات جنيه، ضمن برنامج إصدار بقيمة 20 مليار جنيه، بالتعاون مع شركة إي اف چي هيرميس، في خطوة تستهدف تنويع مصادر التمويل ودعم خطط النمو بالبنك.
- Sun 20 Dec | Dealroom | Egypt's saib bank raises $92.4M in debut bond with EFG Hermes
  https://app.dealroom.co/news/note/egypt-s-saib-bank-raises-92-4m-in-debut-bond-with-efg-hermes
  (page: did not load (403))
- Sun 20 Dec | جريدة حابي | بنك saib يُتم إصدار سندات بقيمة 5 مليارات جنيه بالتعاون مع إي اف چي هيرميس
  https://hapijournal.com/2026/12/20/بنك-saib-يُتم-إصدار-سندات-بقيمة-5-مليارات-جن/
  > بنك saib يُتم إصدار سندات بقيمة 5 مليارات جنيه بالتعاون مع إي اف چي هيرميس ضمن برنامج إصدار سندات بقيمة 20 مليار جنيه رنا ممدوح _ أعلن بنك saib عن إتمام الإصدار الأول لسندات بقيمة 5 مليار جنيه، وذلك ضمن برنامج إصدار سندات بقيمة 20 مليار جنيه، وذلك بالتعاون مع شركة إي اف چي هيرميس.
## CLHO  (1 leads)
- Thu 17 Dec | آراب فاينانس | مستشفى كليوباترا تتعاون مع الذراع الطبية لفواز الحكير لإطلاق مستشفى في الرياض
  https://www.arabfinance.com/ar/news/13917
  (page: only 15 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## JUFO  (1 leads)
- Fri 18 Dec | موقع بصراحة الإخباري | مطالب أهالي جهينة على مائدة التشاور المجتمعي
  https://besraha.com/293548
  > الصرف الصحي والغاز والرصف يتصدرون مطالب أهالي جهينة على مائدة التشاور المجتمعي شاركت النائبة غادة الضبع في جلسة التشاور المجتمعي التي نظمتها الوحدة المحلية لمركز ومدينة جهينة بسوهاج، لبحث مقترحات وأولويات المشروعات المستهدف إدراجها ضمن الخطة الاستثمارية للعام المالي 2027/2028.
## MFPC  (1 leads)
- Sat 19 Dec | جريدة البورصة | 55 مليون دولار تمويلات «المصرى لتنمية الصادرات» لصالح مشروع «موبكو»
  https://alborsaanews.com/2026/12/19/2014616
  > 4.8 مليار جنيه صافى أرباح مجمعة خلال الأشهر التسعة الأولى بنمو 12% يضخ البنك المصرى لتنمية الصادرات، تمويلاته إلى الاستثمارات الصناعية التى تضيف طاقات إنتاجية جديدة أو تسهم فى رفع كفاءة المصانع القائمة، ضمن توجهه لدعم القطاعات الإنتاجية وزيادة القدرة التصديرية، حسبما قال الدكتور أحمد جلال، الرئيس التنفيذى، العضو المنتدب للبنك. [Figures on the page: consolidated; nine months. Check which one each figure is.]
## EFIH  (8 leads)
- Sun 20 Dec | https://www.youlyou.com/ | الرقابة المالية توافق على زيادة رأسمال إي فاينانس إلى 4.43 مليار جنيه
  https://www.youlyou.com/123261
  > 1- الرقابة المالية توافق على نشر إفصاح إي فاينانس بشأن زيادة رأس المال المصدر والمدفوع إلى 4.43 مليار جنيه 2- الشركة تقترح زيادة رأس المال المرخص به من 4 مليارات إلى 8 مليارات جنيه 3- إصدار أسهم مجانية بقيمة 2.494 مليار جنيه بواقع 1.380787 سهم مجاني لكل سهم أصلي
- Sat 19 Dec | جريدة المال | تنفيذًا لتوصيات «منتدى مصر 2026».. «التخطيط» و«إي فاينانس» تبحثان تطوير خريطة تفاعلية للمشروعات وتمويل الشركات الناشئة
  https://almalnews.com/2154969/تنفيذًا-لتوصيات-«منتدى-مصر-2026»-«التخطيط»-و«إي/
  > بحث الدكتور أحمد رستم، وزير التخطيط والتنمية الاقتصادية، مع المهندس إبراهيم سرحان، رئيس مجلس الإدارة والعضو المنتدب لمجموعة «إي فاينانس» للاستثمارات المالية والرقمية، سبل تعزيز التعاون المشترك في مجالات التحول الرقمي والخدمات المالية، وتوظيف الحلول التكنولوجية في تطوير منظومة التخطيط والمتابعة، إلى جانب دعم بيئة ريادة الأعمال والشركات الناشئة في مصر.
- Sat 19 Dec | لحظات نيوز | التخطيط تبحث مع إي فاينانس خريطة تفاعلية للمشروعات
  https://nl7za.com/economy/التخطيط-تبحث-مع-إي-فاينانس-خريطة-تفاعلية-للمشروعات
  > بحث وزير التخطيط والتنمية الاقتصادية أحمد رستم مع مسؤولي مجموعة «إي فاينانس» للاستثمارات المالية والرقمية تطوير «الخريطة المكانية والتفاعلية» للمشروعات التنموية على مستوى الجمهورية، بما يتيح متابعة الموقفين التنفيذي والمالي للمشروعات وربط معدلات الإنفاق بنسب التنفيذ الفعلي.
## BQDC  (8 leads)
- Sat 19 Dec | المصري اليوم | تمويل في 13 يومًا.. «بنك القاهرة» يُعيد هندسة إقراض الشركات المتوسطة وتوسيع خطوط التصدير
  https://www.almasryalyoum.com/news/details/4442881
  > تمويل في 13 يومًا.. «بنك القاهرة» يُعيد هندسة إقراض الشركات المتوسطة وتوسيع خطوط التصدير
- Sat 19 Dec | بنكي | شهادة بلادي السنوية بالجنيه الاسترليني — بنك القاهرة
  https://www.bankygate.com/products/cds/1975
  > شهادة بلادي السنوية بالجنيه الاسترليني شهادة لمدة سنة واحدة بالجنيه الإسترليني، بصرف نصف سنوي، تناسب هدفًا ادخاريًا بعملة أجنبية مع مراعاة سعر الصرف والسيولة. - صرف العائد كل 6 شهور - حد شراء واضح: يمكن التخطيط للربط بدءًا من 100 جنيه إسترليني وفق البيانات المسجلة. ويبدأ الربط من 100 جنيه إسترليني؛
- Sat 19 Dec | Daily News Egypt | Banque du Caire launches streamlined financing framework for medium-sized enterprises
  https://dailynewsegypt.com/2026/12/19/banque-du-caire-launches-streamlined-financing-framework-for-medium-sized-enterprises/
  > Banque du Caire has launched a new financing framework for medium-sized enterprises, aimed at simplifying and accelerating access to finance by improving the customer experience and standardising financing procedures and eligibility criteria. The framework enables eligible companies to access financing solutions more easily and transparently, in line with their operational needs and expansion plans.
## EGAL  (1 leads)
- Sat 19 Dec | تحيا مصر | خلاف عائلي بسبب نشر الملابس ينتهي بوفاة موظف بشركة مصر للألومنيوم في قنا
  https://www.tahiamasr.com/1117066
  (page: did not load (403))
## AMOC  (1 leads)
- Thu 17 Dec | آراب فاينانس | تنفيذ صفقة ذات الحجم الكبير على أسهم أموك
  https://www.arabfinance.com/ar/news/25222
  (page: only 11 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## SKPC  (2 leads)
- Fri 18 Dec | آراب فاينانس | سيدي كرير للبتروكيماويات تعتمد الموازنة الاستثمارية بسعر متوقع للدولار 55 جنيه
  https://www.arabfinance.com/en/news/21217
  (page: only 14 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Thu 17 Dec | آراب فاينانس | سيدي كرير للبتروكيماويات تدرس المشاركة في مشروع إنتاج الصوديوم سيانيد
  https://www.arabfinance.com/ar/news/19684
  (page: only 13 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## EFID  (2 leads)
- Sat 19 Dec | جريدة البورصة | "إيديتا".. توسعات مرتقبة تدفع النمو
  https://alborsaanews.com/2026/12/19/2014665
  > تعتزم شركة «إيديتا للصناعات الغذائية» تشغيل مصنعها الجديد بمدينة السادس من أكتوبر بنهاية الربع الأول من 2027، ويضم 4 خطوط إنتاج، بما يرفع الطاقة الإنتاجية الإجمالية بنحو 10%. كما بدأت الشركة التصنيع فى العراق، وتخطط لإضافة 7 إلى 8 خطوط إنتاج جديدة عبر أسواقها الثلاثة مصر والعراق والمغرب خلال 2027.
- Sat 19 Dec | آراب فاينانس | إيديتا للصناعات الغذائية تقترح توزيع 299.7 مليون جنيه أرباح للمساهمين
  https://www.arabfinance.com/ar/news/8257
  (page: only 13 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## AAPL  (8 leads)
- Sat 19 Dec | The Motley Fool | Apple Is in the Magnificent Seven and Michael Hartnett's "Cloud 9." Which One Is It Really?
  https://www.fool.com/investing/2026/12/19/apple-is-in-the-magnificent-seven-and-michael-hartnetts-cloud-9-which-one-is-it-really/
  > By Patrick Sanders – - Apple finished fiscal 2026 with record revenue of $479 billion, and free cash flow rose nearly 38% to $136 billion. - Its 2.5 billion active devices worldwide give it a direct line to users for rolling out the new Siri AI.
- Sat 19 Dec | FinanceFeeds | Apple Stock Up 2.75% to $337.76 on 3.4x Normal Volume
  https://financefeeds.com/apple-stock-up-2-75-to-337-76-on-146-million-shares-two-days-after-a-sixth-straight-loss/
  (page: only 8 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Sat 19 Dec | shattered.io | Apple Stock Up 20% in 2026, Trades at 37x Earnings
  https://shattered.io/apple-stock-2026-up-20-percent-37x-earnings-valuation-2027-risk-dec-19/
  > Apple stock finished a strong 2026 on December 18 with a gain of roughly 20% year to date, comfortably ahead of the major indexes, according to NAI 500’s year-end analysis. The same report flags the catch.
- Sat 19 Dec | The Globe and Mail | Prediction: $10,000 Invested in Apple Stock Today Will Be Worth This Much in 2031
  https://www.theglobeandmail.com/investing/markets/markets-news/Motley Fool/9361711/prediction-10-000-invested-in-apple-stock-today-will-be-worth-this-much-in-2031/
  > - Apple's new iPhone Duo sold out on its launch day. - Revenue is growing double digits, but management expects a lower gross margin as memory costs soar. - Apple has pricing power and can pass some price increases on to consumers.
- Sat 19 Dec | The Motley Fool | 1 Major Red Flag for Apple Investors in 2027
  https://www.fool.com/investing/2026/12/18/1-major-red-flag-for-apple-investors-in-2027/
- Fri 18 Dec | The Motley Fool | Apple's Newest iPhone Could Kick Off a Big Upgrade Cycle. Is the Stock a Buy Before 2027?
  https://www.fool.com/investing/2026/12/18/apples-newest-iphone-could-kick-off-a-big-upgrade-cycle-is-the-stock-a-buy-before-2027/
- Fri 18 Dec | Business Insider | Apple Inc. (AAPL) Stock Price and Data
  https://www.businessinsider.com/markets/stocks/aapl-stock
- Fri 18 Dec | Yahoo Finance | If Apple and Nvidia Traded at the Same P/E Valuation, This Is How Much Nvidia's Stock Would Be Worth
  https://finance.yahoo.com/markets/stocks/articles/apple-nvidia-traded-same-p-213202745.html
## MSFT  (8 leads)
- Sun 20 Dec | Nacionale | How much Microsoft stock does Satya Nadella own now? About 913,500 shares, worth roughly $413 million
  https://www.nacionale.com/en/articles/how-much-microsoft-stock-does-satya-nadella-own-now-shares-net-worth-pay
  (page: did not load (403))
- Sun 20 Dec | Nacionale | Did Satya Nadella sell his Microsoft stock? The $285 million sale making the rounds happened in 2021
  https://www.nacionale.com/en/articles/did-satya-nadella-sell-microsoft-stock-285-million-2021-washington-capital-gains-tax
  (page: did not load (403))
- Sun 20 Dec | Livemint | Nvidia, Microsoft, Alphabet stocks stumble in 2026 as AI spending outpaces returns: What lies ahead in 2027?
  https://www.livemint.com/market/stock-market-news/nvidia-microsoft-alphabet-stocks-stumble-in-2026-as-ai-spending-outpaces-returns-what-lies-ahead-in-2027-11797734687224.html
  > Wall Street will remember 2026 as the year the artificial intelligence (AI) trade cracked, at least temporarily, as concerns over rising spending, uncertain returns and emerging technology risks weighed on some of the biggest technology stocks.
- Sun 20 Dec | cwibc.co.id | Nadella Sold Microsoft Shares Before Washington Tax Took Effect
  https://cwibc.co.id/en/nadella-microsoft-stock-tax-sale
  (page: did not load (520))
- Sun 20 Dec | CME Group | Microsoft Futures - Settlements
  https://www.cmegroup.com/markets/equities/single-stock/microsoft/settlements
- Sun 20 Dec | TheStreet | Microsoft has a $33 billion business investors may overlook
  https://www.thestreet.com/investing/microsoft-has-a-33-billion-business-investors-may-overlook
- Sat 19 Dec | Foreign Policy Journal | Microsoft (NASDAQ: MSFT) Stock Price Trades At A Five-Year Valuation Low Even As Citi Sees 44% Upside To $650
  https://www.foreignpolicyjournal.com/2026/12/19/microsoft-nasdaq-msft-stock-price-trades-at-a-five-year-valuation-low-even-as-citi-sees-44-upside-to-650/
- Sat 19 Dec | TIKR.com | Opinion: “99% of the Population” Will Barely Feel AI, per Elad Gil. So Who Pays for Microsoft’s Build?
  https://www.tikr.com/blog/elad-gil-99-percent-ai-unaffected-microsoft-capex
## NVDA  (8 leads)
- Sun 20 Dec | Yahoo Finance UK | Prediction: the Nvidia share price could soon soar by 93%!
  https://uk.finance.yahoo.com/news/prediction-nvidia-share-price-could-081000269.html
  > The Nvidia (NASDAQ: NVDA) share price has plunged 45% since an all-time high just a couple of months ago. That's knocked something like $2.5trn off the market-cap. And the chipmaker has already sold out its entire expected 2027 production of AI memory chips. And recent broker price targets already factor in a recovery for Nvidia.
- Sun 20 Dec | Yahoo Finance | Nvidia's Jensen Huang Is '90%' Safe As CEO After Congressional Testimony, Says Dan Ives, But Warns 'Knives Will Be Sharper'
  https://finance.yahoo.com/markets/stocks/articles/nvidias-jensen-huang-90-safe-060548618.html
  > Nvidia's Jensen Huang Is '90%' Safe As CEO After Congressional Testimony, Says Dan Ives, But Warns 'Knives Will Be Sharper' - Ives added that there was considerable nervousness ahead of the congressional testimony of Commerce Secretary Howard Lutnick.
- Sun 20 Dec | Yahoo Finance | The 5 Biggest Risks Nvidia Faces Over the Next 5 Years
  https://finance.yahoo.com/markets/stocks/articles/5-biggest-risks-nvidia-faces-052002233.html
  > 2026 has been a difficult year for the company that has long been the poster child of the artificial intelligence (AI) infrastructure buildout: Nvidia (NASDAQ:NVDA).
- Sun 20 Dec | The Motley Fool | Should You Buy Nvidia Stock Before Jensen Huang's Next Keynote? Here's the Price Where I'd Load Up.
  https://www.fool.com/investing/2026/12/20/should-you-buy-nvidia-stock-before-jensen-huang-s-next-keynote-here-s-the-price-where-i-d-load-up/
  > By Ryan Vanzo – - History says trading Nvidia around Jensen Huang's keynotes doesn't work. - Nvidia trades at under 8 times next year's earnings. - Nvidia's March keynote is coming, but the stock's valuation is the real catalyst. Nvidia (NVDA +2.50%) holds its flagship GTC conference every spring.
- Sun 20 Dec | Nasdaq | Nvidia Stock Is at $141. Can It Get Back to $240 in 2027?
  https://www.nasdaq.com/articles/nvidia-stock-141-can-it-get-back-240-2027
- Sun 20 Dec | Livemint | Nvidia stock down 24% in 2026: Why Wells Fargo, BOA, others are turning cautious despite seeing 42% upside
  https://www.livemint.com/market/stock-market-news/nvidia-stock-down-24-in-2026-why-wells-fargo-boa-others-are-turning-cautious-despite-seeing-42-upside-11797731661540.html
- Sun 20 Dec | TheStreet | Broadcom CEO sends a strong warning to Nvidia investors
  https://www.thestreet.com/investing/stocks/broadcom-ceo-sends-a-strong-warning-to-nvidia-investors
- Sun 20 Dec | Yahoo Finance | ‘I Was Blind’: Jim Cramer Remembers a Dinner Incident With Nvidia CEO Jensen Huang and Advice to ‘Distance Yourself’
  https://finance.yahoo.com/markets/stocks/articles/blind-jim-cramer-remembers-dinner-013004598.html
## AMZN  (8 leads)
- Sun 20 Dec | Benzinga | Jason Calacanis Says Amazon's Delivery Model Fuels Socialism - Amazon.com (NASDAQ:AMZN)
  https://www.benzinga.com/markets/tech/26/12/64326464/jason-calacanis-amazon-delivery-model-socialism
  (page: did not load (403))
- Sun 20 Dec | 24/7 Wall St. | Amazon Could Be the Catalyst Vistra Stock Needs
  https://247wallst.com/investing/2026/12/19/amazon-could-be-the-catalyst-vistra-stock-needs/
  > Amazon Could Be the Catalyst Vistra Stock Needs - Amazon is reportedly pursuing both a long-term nuclear power purchase agreement and investment in new reactors at Vistra’s Beaver Valley facility in Pennsylvania. - The proposal could extend an existing relationship with Amazon while reducing Vistra’s dependence on Texas for incremental AI-related growth. [Figures on the page: nine months; one quarter. Check which one each figure is.]
- Sun 20 Dec | Yahoo Finance | Amazon loses NYC delivery fight, warns of potential $5 fee
  https://finance.yahoo.com/economy/policy/articles/amazon-loses-nyc-delivery-fight-003700507.html
  > Amazon spent years convincing Americans that they can rely on fast, affordable delivery. But in America's largest metropolis, a serious obstacle may soon confront the retail behemoth's ability to provide everything from last-minute Christmas presents to household necessities at competitive prices.
## GOOGL  (8 leads)
- Sun 20 Dec | Investing.com | Grace Meng reports Alphabet buys, L3Harris stock sale
  https://www.investing.com/news/company-news/grace-meng-reports-alphabet-buys-l3harris-stock-sale-93CH-5096888
  (page: did not load (403))
- Sun 20 Dec | Investing.com Nigeria | Form 4 Alphabet Inc Class C For: 20 December By Investing.com
  https://ng.investing.com/news/stock-market-news/form-4-alphabet-inc-class-c-for-20-december-93CH-2870030
  (page: did not load (403))
- Sun 20 Dec | Livemint | Alphabet stock to rally 82% in 2027? How Google's AI chips can unlock new revenue stream beyond Search, Cloud and Gemini
  https://www.livemint.com/market/stock-market-news/alphabet-stock-to-rally-82-in-2027-how-googles-ai-chips-can-unlock-new-revenue-stream-beyond-search-cloud-and-gemini-11797738581543.html
  > As 2026 draws to a close, artificial intelligence (AI) stocks have had a challenging year. The concerns are not about the industry's growth prospects, but rather the soaring investments required to develop AI technology and uncertainty over when those investments will translate into meaningful returns.
## META  (8 leads)
- Sun 20 Dec | Simply Wall St | How UK WhatsApp AI Probe Will Impact Meta (META) Investors
  https://simplywall.st/stocks/us/media/nasdaq-meta/meta-platforms/news/how-uk-whatsapp-ai-probe-will-impact-meta-meta-investors
  > - The UK Competition and Markets Authority has opened an antitrust probe into whether Meta Platforms restricted rival AI agents on WhatsApp while giving its own Muse assistant prominent access, and is considering interim measures that would force Meta to restore previous terms for third party AI agents during the investigation.
- Sun 20 Dec | Yahoo Finance | Meta Power Deal Might Change The Case For Investing In Vistra (VST)
  https://finance.yahoo.com/energy/articles/meta-power-deal-might-change-041241881.html
  > - Vistra has entered long-term power deals with Meta for 2,609 MW of carbon-free supply and joined a $2.3b Midland data center and generation campus with Diamondback and KKR's Helix Digital Infrastructure, tying its fleet more tightly to technology-driven demand.
- Sat 19 Dec | Barchart.com | 500 Million Reasons to Buy Meta Platforms Stock Today
  https://www.barchart.com/story/news/9365947/500-million-reasons-to-buy-meta-platforms-stock-today
  (page: only 0 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## TSLA  (8 leads)
- Sun 20 Dec | Nasdaq | Prediction: Where SpaceX Stock Goes After the Tesla Merger Decision
  https://www.nasdaq.com/articles/prediction-where-spacex-stock-goes-after-tesla-merger-decision
  (page: did not load (TimeoutError))
- Sun 20 Dec | TIKR.com | Tesla Built Its 30,000th Megapack 2 XL, Over 117 GWh in 4 Years. Can Energy Carry Tesla While Cars Stall?
  https://www.tikr.com/blog/tesla-built-its-30000th-megapack-2-xl-over-117-gwh-in-4-years-can-energy-carry-tesla-while-cars-stall
  > - Tesla’s California Megafactory just built its 30,000th Megapack 2 XL, adding up to more than 117 GWh of energy storage in four years. - Energy earns Tesla’s best margins but made up only about a tenth of third-quarter revenue, too small to carry the company yet.
- Sun 20 Dec | Foreign Policy Journal | Tesla (NASDAQ: TSLA) Needs 20 Million Robotaxis To Justify Ark Invest's $4,400 Price Target — It Currently Has 1,450
  https://www.foreignpolicyjournal.com/2026/12/19/tesla-nasdaq-tsla-needs-20-million-robotaxis-to-justify-ark-invests-4400-price-target-it-currently-has-1450/
  (page: only 8 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Sat 19 Dec | The Motley Fool | Bought Tesla Stock for the SpaceX Merger? Here Are Your 3 Options Now.
  https://www.fool.com/investing/2026/12/19/bought-tesla-stock-for-the-spacex-merger-here-are-your-3-options-now/
  > By Thomas Niel – - Tesla tumbled by double digits following news earlier this month that the EV maker had terminated merger talks with Space Exploration Technologies, aka SpaceX. - Even as merger talks are off the table, Tesla still has many growth catalysts of its own.
- Sat 19 Dec | Yahoo Finance | Tesla (TSLA) Stock Looks Fully Priced Despite Big Sales Ambitions
  https://finance.yahoo.com/markets/stocks/articles/tesla-tsla-stock-looks-fully-230708888.html
- Sat 19 Dec | The Globe and Mail | Bill Ackman Owns 30 Million Uber Shares. Jim Cramer Says Avoid the Stock as Waymo and Tesla Robotaxis Close In
  https://www.theglobeandmail.com/investing/markets/stocks/TSLA/pressreleases/9366525/bill-ackman-owns-30-million-uber-shares-jim-cramer-says-avoid-the-stock-as-waymo-and-tesla-robotaxis-close-in/
- Sat 19 Dec | The Motley Fool | Cathie Wood’s Ark Invest Predicts Tesla Stock Will Soar 1,031% by 2031. Time to Buy?
  https://www.fool.com/investing/2026/12/19/cathie-wood-s-ark-invest-predicts-tesla-stock-will-soar-1-031-by-2031-time-to-buy/
- Sat 19 Dec | TIKR.com | Tesla Can Cut $5 Off a Ride and “Still Come Out a Dollar Ahead” of Uber, Says Jim Cramer
  https://www.tikr.com/blog/tesla-can-cut-5-off-a-ride-and-still-come-out-a-dollar-ahead-of-uber-says-jim-cramer
## JPM  (8 leads)
- Sun 20 Dec | Benzinga | Bernie Sanders Pushes 10% Credit Card Interest Rate Cap - JPMorgan Chase (NYSE:JPM)
  https://www.benzinga.com/news/politics/26/12/64326630/bernie-sanders-10-percent-credit-card-interest-rate-cap
  (page: did not load (403))
- Sun 20 Dec | TIKR.com | AeroVironment Is Down Two-Thirds From Its January High. JPMorgan Still Sees $185
  https://www.tikr.com/blog/aerovironment-is-down-two-thirds-from-its-january-high-jpmorgan-still-sees-185
  > - JPMorgan cut its AeroVironment price target to $185 from $210 on Dec. 18 but kept its Overweight rating. The new target still sits 34.7% above the stock price. The stock now trades at 35x forward earnings, against a five-year average of 52x.
- Sat 19 Dec | TIKR.com | Banks Face “a Massive Capex Cycle” for a Post-Quantum World, per Josh Brown. That’s Bad News for JPMorgan
  https://www.tikr.com/blog/banks-face-a-massive-capex-cycle-for-a-post-quantum-world-per-josh-brown-thats-bad-news-for-jpmorgan
  > - Microsoft moved its post-quantum encryption target up to the end of 2027, and JPMorgan CEO Jamie Dimon has reportedly set a July 2027 target for parts of his bank. - Banks have to pay for this security work before it brings in any revenue, which is bad news for JPMorgan’s 20% returns.
## XOM  (8 leads)
- Sun 20 Dec | Türkiye Today | Iraq offers lucrative oil deals to ExxonMobil, Chevron as OPEC tensions grow
  https://www.turkiyetoday.com/business/iraq-offers-lucrative-oil-deals-to-exxonmobil-chevron-as-opec-tensions-grow-3234890
  > Iraq is offering more profitable oil contracts to U.S. energy giants ExxonMobil and Chevron in an effort to boost crude production, attract billions of dollars in foreign investment and develop export routes bypassing the Strait of Hormuz, Bloomberg reported.
- Sun 20 Dec | Muslim Network TV | Iraq reaches preliminary agreements with ExxonMobil and Chevron
  https://www.muslimnetwork.tv/iraq-reaches-preliminary-agreements-with-exxonmobil-and-chevron/
  > BAGHDAD, Iraq (MNTV) — Iraq has reached preliminary agreements with US energy companies ExxonMobil and Chevron covering major oil field development and infrastructure projects in the country’s south, marking progress toward expanding its petroleum production capacity.
- Sun 20 Dec | Moneycontrol.com | Iraq woos ExxonMobil, Chevron with sweeter oil deals, risks showdown with OPEC
  https://www.moneycontrol.com/news/business/iraq-woos-exxonmobil-chevron-with-sweeter-oil-deals-risks-showdown-with-opec-14107719.html
  > Iraq is offering lucrative new contracts to lure US oil companies back to its vast crude fields, a move its leaders say will boost revenue and help fund pipelines to bypass the Strait of Hormuz. It could also raise tensions with OPEC. Negotiations with ExxonMobil Holdings Corp.
- Sat 19 Dec | TIKR.com | Mizuho Just Upgraded ExxonMobil. Here’s What Changed
  https://www.tikr.com/blog/mizuho-just-upgraded-exxonmobil-heres-what-changed?ref=tikrblog
  > - Mizuho upgraded ExxonMobil to Outperform from Neutral on Dec. 18 and raised its price target to $192 from $187, 25% above the stock’s price. - ExxonMobil sits 18% below its October high after oil prices fell, even though it plans more production and $20 billion of buybacks in 2027.
- Sat 19 Dec | GuruFocus | LMG Wealth Partners, LLC's ExxonMobil Holdings Corp(XOM) Holding History
  https://www.gurufocus.com/guru-portfolio/LMG Wealth Partners, LLC/XOM
- Sat 19 Dec | Howl.link | ExxonMobil, TotalEnergies and Santos approve $13.85bn Papua LNG project targeting first gas in 2031
  https://t.co/hfoLWfa1Uz
- Sat 19 Dec | machinetools.economictimes.indiatimes.com | ExxonMobil eyes Indonesia's manufacturing upswing as factory maintenance demand grows
  https://machinetools.economictimes.indiatimes.com/news/metal-forming-fabrication-operations/exxonmobil-eyes-indonesias-manufacturing-upswing-as-factory-maintenance-demand-grows/136877754
- Sat 19 Dec | Indian Chemical News | ExxonMobil takes final investment decision on Papua LNG project, targets 2031 startup
  https://www.indianchemicalnews.com/gas/exxonmobil-takes-final-investment-decision-on-papua-lng-project-targets-2031-startup-33077
## AVGO  (8 leads)
- Sun 20 Dec | TheStreet | Broadcom CEO sends a strong warning to Nvidia investors
  https://www.thestreet.com/investing/stocks/broadcom-ceo-sends-a-strong-warning-to-nvidia-investors
  (page: did not load (403))
- Sat 19 Dec | Simply Wall St | Is Broadcom (AVGO) Fully Valued Following Its TrueSource Security Launch?
  https://simplywall.st/stocks/us/semiconductors/nasdaq-avgo/broadcom/news/is-broadcom-avgo-fully-valued-following-its-truesource-secur
  > Broadcom (AVGO) just rolled out new continuous security features for its TrueSource Data Services platform, tightening how enterprises manage and patch open source databases that underpin critical applications across hybrid cloud setups.
- Sat 19 Dec | FinanceFeeds | Broadcom Stock at $391 Goes Ex-Dividend Monday: The $0.72 Payout After Musk’s SpaceX Chip Denial
  https://financefeeds.com/broadcom-stock-at-391-goes-ex-dividend-monday-the-0-72-payout-after-musks-spacex-chip-denial/
  (page: only 8 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## BRK.B  (8 leads)
- Sun 20 Dec | CEOWORLD magazine | Berkshire Added $15.3 Billion in Short-Term Treasury Bills
  https://ceoworld.biz/2026/12/20/berkshire-added-15-3-billion-in-short-term-treasury-bills/
  > Berkshire cash and Treasury bills reached a combined $372.8 billion in the Berkshire Hathaway insurance and other reporting group on September 30, 2026. The comparable total was $369.2 billion on December 31, 2025. Cash and equivalents fell $11.7 billion, while short-term bill investments rose $15.3 billion.
- Sun 20 Dec | CEOWORLD magazine | Berkshire Hathaway Buys $308.4 Million of Delta Air Lines Stock
  https://ceoworld.biz/2026/12/20/berkshire-hathaway-buys-308-4-million-of-delta-air-lines-stock/
  > The filing shows how much the conglomerate paid across three sessions and identifies the insurance subsidiary that owns the shares as Berkshire enters its post-Buffett era.
- Sun 20 Dec | AFR | How to be the Warren Buffett of ideas
  https://www.afr.com/world/europe/how-to-be-the-warren-buffett-of-ideas-20261220-p61ns2
  > As of the third quarter of 2026, Berkshire Hathaway’s largest holdings were Apple, American Express, Coca-Cola, Alphabet and, if readers can contain their excitement, Bank of America. If we count Alphabet as Google, none of these companies was founded in this century.
## WMT  (8 leads)
- Sat 19 Dec | The Globe and Mail | Analysts Offer Insights on Consumer Goods Companies: General Mills (GIS) and Walmart (WMT)
  https://www.theglobeandmail.com/investing/markets/markets-news/Tipranks/9362731/analysts-offer-insights-on-consumer-goods-companies-general-mills-gis-and-walmart-wmt/
  > Analysts Offer Insights on Consumer Goods Companies: General Mills (GIS) and Walmart (WMT) Analysts have been eager to weigh in on the Consumer Goods sector with new ratings on General Mills (GIS) and Walmart (WMT).
- Sat 19 Dec | AD HOC NEWS | Walmart stock: India court pauses Myntra probe until January 25
  https://www.ad-hoc-news.de/boerse/news/corporate-news/walmart-stock-india-court-pauses-myntra-probe-until-january-25/70688921
  > Walmart stock last traded at 114.16 euros on Lang & Schwarz at 11:18 CET on Saturday, December 19, 2026, 0.44 percent below the Xetra close of Friday, December 18, 2026. An Indian court on Tuesday, December 15, paused federal proceedings involving Myntra, the fashion website owned by Walmart's Flipkart, according to Reuters.
- Sat 19 Dec | CNN | Americans have moved on from hating Walmart. Here’s why
  https://www.cnn.com/2026/12/19/business/walmart-reputation-affordability-ai
  > - Americans' economic anxieties have shifted to Amazon, AI and data centers. Walmart seems quaint by comparison. - Walmart raised its wages and poured billions into e-commerce to win over younger, wealthier shoppers over the last decade. - Walmart was once mocked in pop culture and considered lowbrow.
## V  (8 leads)
- Sun 20 Dec | Cebu Daily News | China opens visa-free travel to Hainan for Filipinos
  https://cebudailynews.inquirer.net/795778/china-opens-visa-free-travel-to-hainan-for-filipinos
  > China opens visa-free travel to Hainan for Filipinos The Chinese Embassy in Manila on Friday reminded Filipinos that they can travel to China’s Hainan province without a visa for stays of up to 30 days, following Beijing’s expansion of the island’s visa-free entry program to include 20 additional countries.
- Sat 19 Dec | TIKR.com | BMO Raises Its Visa Target to $485. Is It Still Too Low?
  https://www.tikr.com/blog/bmo-raises-its-visa-target-to-485-is-it-still-too-low
  > - BMO Capital raised its Visa price target to $485 from $438 on Dec. 18 and kept its Outperform rating, and Truist raised its own target the same day. - BMO’s case rests on Visa’s core card network plus faster growth in services and commercial payments, and Mastercard’s latest quarter shows the whole industry growing.
- Sat 19 Dec | Crypto.com | Convert Visa Inc. (V) to United States Dollar (USD)
  https://crypto.com/en/price/tokenized-stocks/v-token/usd
  (page read: it never names the company, so probably not about it: skip)
## ORCL  (8 leads)
- Sun 20 Dec | Investing.com India | Form 4 Oracle Corporation For: 20 December By Investing.com
  https://in.investing.com/news/stock-market-news/form-4-oracle-corporation-for-20-december-93CH-5766814
  (page: did not load (403))
- Sun 20 Dec | Simply Wall St | Oracle (ORCL) Gets Project Jupiter Pipeline Approval and Unveils Clinical AI Tools
  https://simplywall.st/stocks/us/software/nyse-orcl/oracle/news/oracle-orcl-gets-project-jupiter-pipeline-approval-and-unvei
  > - Oracle (NYSE: ORCL) secured regulatory approval for a gas pipeline tied to its Project Jupiter AI data center that will support OpenAI workloads. - The Project Jupiter facility is designed to supply next generation compute capacity for large scale artificial intelligence training and inference.
- Sat 19 Dec | TheStreet | Cramer’s OpenAI warning sends a signal to Oracle stock investors
  https://www.thestreet.com/investing/stocks/cramers-openai-warning-sends-a-signal-to-oracle-stock-investors
  (page: did not load (403))
## COST  (8 leads)
- Sat 19 Dec | Simply Wall St | How Investors Are Reacting To Costco (COST) Strong Q1 Earnings
  https://simplywall.st/stocks/us/consumer-retailing/nasdaq-cost/costco-wholesale/news/how-investors-are-reacting-to-costco-cost-strong-q1-earnings
  > - Costco Wholesale reported fiscal Q1 2027 results for the period ended November 22, 2026, with revenue of US$75,767 million and net income of US$2,514 million, supported by membership income, digitally enabled sales and a growing warehouse base.
- Sat 19 Dec | Seeking Alpha | Insider trades: Walt Disney, Adobe, Costco among notable names (U)
  https://seekingalpha.com/news/4684659-insider-trades-walt-disney-adobe-costco-among-notable-names
  (page: only 40 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Sat 19 Dec | TradingView | Insider trades: Walt Disney, Adobe, Costco among notable names
  https://www.tradingview.com/news/seekingalpha:5c3088d78094b:0-insider-trades-walt-disney-adobe-costco-among-notable-names/
  (same wording as the Seeking Alpha story above: one source, not two)
- Sat 19 Dec | Yahoo Finance | Costco Is Opening 6 New Stores in Early 2027 — and One U.S. State Is Getting Two of Them
  https://finance.yahoo.com/small-business/articles/costco-opening-6-stores-early-132200310.html
  > Costco shoppers in two U.S. states could soon have a shorter drive to stock up on their favorite Kirkland Signature products, oversized bakery treats and famously affordable hot dogs.
- Sat 19 Dec | Yahoo Finance | Costco's New Pre-Scanning Checkout System Aims to Speed Up Your Shopping Experience
  https://finance.yahoo.com/small-business/articles/costcos-pre-scanning-checkout-system-124500621.html
- Sat 19 Dec | BroBible | California Woman Makes Simple Request With Her Costco Pizza Order. Then The Cashier Says Something Bewildering: ‘They Were Just Lazy’
  https://brobible.com/culture/article/costco-food-court-pizza-aluminum-foil/
- Sat 19 Dec | JournalArta | Costco’s digital sales jump 19.6% as delivery and AI tools expand
  https://journalarta.com/en/2026/12/19/costcos-digital-sales-jump-19-6-as-delivery-and-ai-tools-expand/
- Sat 19 Dec | Yahoo Finance | Costco, Sam’s Club finally agree on key store policy
  https://finance.yahoo.com/small-business/articles/costco-sam-club-finally-agree-000000754.html
## NFLX  (8 leads)
- Sat 19 Dec | Barchart.com | Netflix Stock Has Fallen 45% and Trades Cheap, But Here’s Why Caution Is Warranted
  https://www.barchart.com/story/news/9366530/netflix-stock-has-fallen-45-and-trades-cheap-but-heres-why-caution-is-warranted
  (page: only 0 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Sat 19 Dec | The Motley Fool | Netflix Just Made a $4 Billion Bet. Here's Why It Could Pay Off Big Time
  https://www.fool.com/investing/2026/12/19/netflix-just-made-a-usd4-billion-bet-here-s-why-it-could-pay-off-big-time/
  > - Netflix reportedly outbid several peers for the U.S. rights to the 2030 and 2034 World Cups. - The deal could lift engagement and advertising as Netflix leans into live sports. - With the stock down 45% near a decade-low multiple, the bet looks worth taking. Netflix (NFLX +1.74%) is going through a rough stretch.
- Sat 19 Dec | Stocktwits | NFLX Stock Jumps 4%: Netflix Reportedly Wins Streaming Rights For FIFA World Cup For Two Years, Outbidding Fox, Amazon
  https://stocktwits.com/news-articles/markets/equity/nflx-stock-jumps-4-netflix-reportedly-wins-streaming-rights-for-fifa-world-cup-for-two-years-outbidding-fox-amazon/cN58ZGXR9zG
  > Netflix (NFLX) share price gained 4% on Friday on reportedly winning U.S. media rights in both English and Spanish to the 2030 and 2034 FIFA Men’s World Cups, outbidding competitors including Fox Corp.(FOXA) and Amazon.com Inc.(AMNZ), Bloomberg reported.
## INTC  (8 leads)
- Sun 20 Dec | JournalArta | Former SEC regulator questions oversight of government stock purchases after Intel stake
  https://journalarta.com/en/2026/12/20/former-sec-regulator-questions-oversight-of-government-stock-purchases-after-intel-stake/
  > Former SEC regulator questions oversight of government stock purchases after Intel stake The federal government’s Intel stake and reported interest in Nvidia have raised questions about disclosure, conflicts of interest and who would review a Treasury stock purchase.
- Sun 20 Dec | TradingKey | Intel Shares Drop Over 60% From 52-Week High: Is Turnaround Story Losing Appeal?
  https://www.tradingkey.com/analysis/stocks/us-stocks/262355307-intel-slumps-over-60-from-52-week-high-turnaround-intc-tradingkey
  > Intel Shares Drop Over 60% From 52-Week High: Is Turnaround Story Losing Appeal? Intel’s stock has fallen over 60% from its peak amid a soft fourth-quarter outlook, persistent PC market weakness, and ongoing foundry losses. [Figures on the page: first half; one quarter. Check which one each figure is.]
- Sun 20 Dec | Simply Wall St | 3 Arizona Infrastructure Stocks Linked To TSMC And Intel Chip Expansion
  https://simplywall.st/stocks/us/capital-goods/nasdaq-strl/sterling-infrastructure/news/3-arizona-infrastructure-stocks-linked-to-tsmc-and-intel-chi
  > Arizona’s semiconductor buildout is turning desert land into one of the most closely watched construction and utilities stories in the market, and investors do not want to be late to that party.
## LLY  (8 leads)
- Sat 19 Dec | Seeking Alpha | Eli Lilly and Company (LLY) Innovation Day: Incretin Pipeline, Manufacturing Expansion and Growth Strategy - Slideshow
  https://seekingalpha.com/article/4979214-eli-lilly-and-company-lly-innovation-day-incretin-pipeline-manufacturing-expansion-and-growth
  (page: did not load (403))
- Sat 19 Dec | AOL.com | Novo's newest weapon could shake up its fight with Lilly
  https://www.aol.com/articles/novos-newest-weapon-could-shake-193300000.html
  > Anyone who has priced a weight-loss shot without insurance knows the bill can top $300 a month. Starting in January, cash buyers will have a new weekly option that costs less than the two most popular brands. Novo needed this approval because Eli Lilly now sells more of these drugs in the U.S.
- Sat 19 Dec | Hoodline | Huntsville TIF 8: $230M District Near Eli Lilly Site
  https://hoodline.com/2026/12/huntsville-s-new-tax-district-unlocks-230m-for-roads-school-near-eli-lilly-plant/
  > Huntsville has locked in a new financing district expected to generate up to $230 million for roads, a new school and other infrastructure in the fast-growing Limestone County corridor that includes the site of Eli Lilly and Company's more than $6 billion manufacturing campus.
Read 76 lead pages for you (logged in the research log); open a page only where the excerpt is not enough.
- No leads: PHDC, ABUK, ALCN, EAST, EMFD.
