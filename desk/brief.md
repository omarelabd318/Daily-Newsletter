# Desk brief, Wednesday, December 9, 2026

Built by run_data.py. Work for the run, not for publication.

## Steps
- **intraday**: ok in 289s (GitHub Actions). GLOBAL week and month: hourly from TradingView, brent, gold_usd, dxy, btc
- **rates**: ok in 1s (GitHub Actions). Rates: VIX to 2026-12-08 (21.83); Treasury yields to 2026-12-08 (10-year 5.01%).
- **valuation**: ok in 23s (GitHub Actions). LLY: $1.34tn, P/E (last 12 months) 44.5, Forecast P/E (fiscal 2026) 39.8 (the four quarters to Sep 2026)
- **movers**: ok in 12s (GitHub Actions). Market values: 39 of 39 updated
- **calendar**: ok in 0s (GitHub Actions). 2027-02-22 BRK.B results  2026-12-31
- **indicators**: ok in 0s (GitHub Actions). indicators: 49 series; EGX30 mixed, RSI 51.5
- **fairvalue**: ok in 1s (GitHub Actions). fair value: 53 stocks, k 16.5%, median P/E 9.5; cheapest AMOC +107%, MASR +80%, ORWE +77%; dearest ARAB -66%, LCSW -67%, BTFH -72%
- **views**: ok in 0s (GitHub Actions). 2026-11-09-egal-earnings: open -> wrong  (Egypt Aluminium closed at 289.29 on December 8, below the 290 that makes the call wrong.)
- **results**: ok in 57s (GitHub Actions). 
- **news**: ok in 177s (GitHub Actions). 
- **leads**: ok in 118s (GitHub Actions). 
- **sources**: english.mubasher.info: 4 failed, 0 needed a retry (fetch_movers.py); query2.finance.yahoo.com: 4 failed, 0 needed a retry (fetch_intraday.py); data.sec.gov: 7 failed, 0 needed a retry (results_due.py); news.google.com: 1 failed, 21 needed a retry (stock_news.py).

## Since the last desk (2026-12-08, closes as of 2026-12-07)
- EGX sessions to cover: 2026-12-08. Flows still missing for: 2026-12-08 (add each to desk/flows.json, with its links).
- News leads reach back 2 days. Write the sections, stories and stock news across every session since the last desk, not only the latest one; the movers of the sessions in between are under "missed" below.

## What moved (latest close against the one before)
- EGX30 51,230.10 (-0.19%); EGX70 EWI 17,211.50 (-0.98%); USD/EGP 54.09 (-0.07%); Gold 21K 5,935.00 (+0.08%); Brent 90.63 (+0.82%); S&P 500 7,257.08 (+0.48%); Nasdaq 24,026.10 (+0.84%); Bitcoin 48,178.00 (+1.40%)
- Desk stocks that moved 3% or more (each needs its leads opened and a stock line in the research log): AMOC -4.0%, MSFT +4.0%, ABUK -3.6%.
- Trend and momentum worth a mention (description only, never a reason on its own):
    - ABUK: Turning down: below both its 50-day average (15.8% under) and its 200-day (14.8% under), though the 50-day is still above the 200-day; RSI 33, neither stretched nor washed out; momentum turned down today (MACD crossed its signal line).
    - EFID: In an uptrend: above its 50-day average, which is above the 200-day; RSI 58, neither stretched nor washed out; momentum turned down today (MACD crossed its signal line).
    - AVGO: In a downtrend: below its 50-day average, which is below the 200-day; RSI 45, neither stretched nor washed out; momentum turned down today (MACD crossed its signal line).
    - NVDA: In a downtrend: below its 50-day average, which is below the 200-day; RSI 31, neither stretched nor washed out; the 50-day average crossed below the 200-day 7 sessions ago; momentum turned down today (MACD crossed its signal line).
    - TSLA: Turning down: below both its 50-day average (4.6% under) and its 200-day (4.2% under), though the 50-day is still above the 200-day; RSI 42, neither stretched nor washed out; the 50-day average crossed above the 200-day 3 sessions ago; momentum turned down today (MACD crossed its signal line).

## Movers that still need a reason (top five each way, 5% or more)
- EGX LKGP (The Holding Company for Financial Investment - The Lakah Group) +7.3%; EGX CCRS (Gulf Canadian Real Estate Investment) +7.3%; EGX ATLC (Al Tawfeek Leasing Company-A.T.LEASE) +6.7%; EGX EBSC (Osool ESB Securities Brokerage) +6.5%; EGX NCCW (Nasr Co. for Civil Works) +5.8%; EGX GTWL (Golden Textiles & Clothes Wool) -10.0%; EGX COPR (Cooper for Commercial Investment & Real Estate Development) -6.0%; US FRHC (Freedom Holding) +20.7%; US CHTR (Charter Communications) +11.5%; US APP (AppLovin) +11.4%; US SAIL (SailPoint) +11.1%; US FTNT (Fortinet) +9.6%; US SMMT (Summit Therapeutics) -10.4%; US AZO (AutoZone) -6.7%; US JKHY (Jack Henry & Associates) -6.5%; US PRAX (Praxis Precision Medicines) -5.6%; US TOL (Toll Brothers) -5.5%

Leads for them (open before using; never guess a reason):
```
EGX: Mubasher's list failed (HTTP Error 401: Unauthorized); reading the session from TradingView
EGX: 2026-12-08 (TradingView's closes; Mubasher's list refused), 194 stocks
EGX week and month: EGX stocks trading at least EGP 1m a day on average (203)
US: 2026-12-08, 835 companies
US week and month: US companies worth $10bn or more (833)
EGX30 heatmap: 2026-12-08, 31 members
US heatmap: 2026-12-08, 100 members
Market values: 39 of 39 updated

# EGX 2026-12-08
## LKGP +7.3%  The Holding Company for Financial Investment - The Lakah Group
- no headlines found
## CCRS +7.3%  Gulf Canadian Real Estate Investment
- no headlines found
## ATLC +6.7%  Al Tawfeek Leasing Company-A.T.LEASE
- no headlines found
## EBSC +6.5%  Osool ESB Securities Brokerage
- no headlines found
## NCCW +5.8%  Nasr Co. for Civil Works
- no headlines found
## GTWL -10.0%  Golden Textiles & Clothes Wool
- no headlines found
## COPR -6.0%  Cooper for Commercial Investment & Real Estate Development
- no headlines found
## DTPP -4.6%  Delta for Printing & Packaging
- no headlines found
## SCFM -4.5%  South Cairo & Giza Mills & Bakeries
- no headlines found
## KABO -4.1%  El Nasr Clothing & Textiles
- no headlines found

# US 2026-12-08
## FRHC +20.7%  Freedom Holding
- Wed 09 Dec | Kitsap Sun | S&P Rates Freedom Holding’s Kazakhstan Bank Without Government Support
  https://www.kitsapsun.com/press-release/story/835071/sp-rates-freedom-holdings-kazakhstan-bank-without-government-support/
  (page: did not load (402))
- Wed 09 Dec | Yahoo Finance | Freedom Holding (FRHC) Jumped, But What Is Behind The Latest Attention?
  https://finance.yahoo.com/markets/stocks/articles/freedom-holding-frhc-jumped-behind-042320945.html
  > Why the SEC fraud case against Freedom Holding matters for investors The SEC's civil fraud lawsuit against Freedom Holding (FRHC) centers on allegations of misleading disclosures about access to U.S.
- Wed 09 Dec | Stock Titan | Freedom Holding (FRHC) Stock Chart & Technical Analysis
  https://www.stocktitan.net/charts/FRHC/
- Tue 08 Dec | TradingView | Freedom Holding CEO reaffirms commitment to Nasdaq listing
  https://www.tradingview.com/news/seekingalpha:17d0c8226094b:0-freedom-holding-ceo-reaffirms-commitment-to-nasdaq-listing/
  > Freedom Holding CEO reaffirms commitment to Nasdaq listing Less than 1 min read - Freedom Holding ) founder and CEO Timur Turlov said on Tuesday that the company remains committed to maintaining its Nasdaq listing and complying with applicable regulatory requirements.
## CHTR +11.5%  Charter Communications
- Wed 09 Dec | Yahoo Finance | Charter Communications (CHTR) Joins Telco Rally as Merger Buzz Heats Up
  https://finance.yahoo.com/markets/stocks/articles/charter-communications-chtr-joins-telco-051414109.html
  > (NASDAQ:CHTR) is one of the 10 Stocks Racking Up Massive Gains Despite Market Jitters. [Figures on the page: one quarter; attributable to shareholders. Check which one each figure is.]
- Tue 08 Dec | GuruFocus | Is It Too Late to Buy Charter Communications Inc (CHTR) After 11.5% Rally? GF Value Says Undervalued
  https://www.gurufocus.com/news/9245992/is-it-too-late-to-buy-charter-communications-inc-chtr-after-115-rally-gf-value-says-undervalued
  (page: did not load (403))
- Tue 08 Dec | Barron's | Nvidia, Micron, SpaceX, Tesla, Charter, Toll Brothers, and More Stocks That Explain Today’s Market
  https://www.barrons.com/articles/nvidia-amd-bloom-spacex-gamestop-and-more-stocks-that-explain-todays-market-d7807206
  (page: did not load (401))
- Tue 08 Dec | Barron's | U.S. Markets Closed Up Tuesday; Charter Communications Topped Leaders
  https://www.barrons.com/articles/u-s-markets-closed-up-tuesday-charter-communications-topped-leaders-bd7b7364
  (page: did not load (401))
## APP +11.4%  AppLovin
- Wed 09 Dec | Invezz | AppLovin stock: Why the analyst who warned on Nvidia and Jensen Huang is now short
  https://invezz.com/za/news/2026/12/09/applovin-stock-why-the-analyst-who-warned-on-nvidia-and-jensen-huang-is-now-short/
  > AppLovin stock: Why the analyst who warned on Nvidia and Jensen Huang is now short Buy APP put spread (e.g., long 1–3 month ATM puts, short lower-strike puts) to monetize a gap-fill and sentiment unwind.
- Wed 09 Dec | Yahoo Finance | AppLovin Corp. (APP) Gets Double Boost From Investors, Analyst
  https://finance.yahoo.com/markets/stocks/articles/applovin-corp-app-gets-double-051618216.html
  > (NASDAQ:APP) is one of the 10 Stocks Racking Up Massive Gains Despite Market Jitters. AppLovin extended gains for a second day on Tuesday, surging 11.40 percent to finish at $433.38 apiece, after being named a top pick by Stifel, alongside Meta Platforms.
- Wed 09 Dec | Quantisnow | Why does AppLovin's Foroughi get less stock per dollar at $433 than he did at $341?
  https://www.quantisnow.com/desk/marcus-bell/marcus-why-does-applovin-s-foroughi-get-less-stock-per-2026-12-08
  (page: did not load (403))
- Wed 09 Dec | www.tokenpost.com | AppLovin Shares Rise 11.4% as Culper Short Report Draws Rebuttal
  https://www.tokenpost.com/news/investing/71554
  > AppLovin shares finished at $433.38 on Dec. 8, rising 11.4% as Culper Research disclosed a short position and challenged the advertising company’s e-commerce growth. Culper examined 21,727 websites with AppLovin’s AXON Pixel installed as of Nov.
## SAIL +11.1%  SailPoint
- Wed 09 Dec | Simply Wall St | SailPoint Results Put Datadog Stock Growth Opportunities In Focus
  https://simplywall.st/stocks/us/software/nasdaq-ddog/datadog/news/sailpoint-results-put-datadog-stock-growth-opportunities-in
  > - Datadog gained investor attention after robust results from peer SailPoint highlighted strong enterprise security demand and reinforced interest in Datadog's observability and security platform in the context of growing AI and cloud workloads.
- Wed 09 Dec | Insider Monkey | SailPoint (SAIL) Gets Double-Digit Boost From Strong Q3
  https://www.insidermonkey.com/news/sailpoint-sail-gets-double-digit-boost-from-strong-q3-1876044/?amp=1
- Wed 09 Dec | Yahoo Finance | SailPoint (SAIL) Gets Double-Digit Boost From Strong Q3
  https://finance.yahoo.com/markets/stocks/articles/sailpoint-sail-gets-double-digit-051903389.html
  > (NASDAQ:SAIL) is one of the 10 Stocks Racking Up Massive Gains Despite Market Jitters. SailPoint snapped a two-day losing streak on Tuesday, jumping 11.12 percent to close at $26.19 apiece, as investors cheered its strong earnings performance in the third quarter of fiscal year 2027. [Figures on the page: nine months; one quarter. Check which one each figure is.]
- Wed 09 Dec | Stock Titan | A 10% holder of SailPoint (SAIL) proposes selling 60,492 shares with a listed market value of $1.58M.
  https://www.stocktitan.net/sec-filings/SAIL/144-sail-point-inc-sec-filing-c2623e9cb016.html
  > SailPoint 10% holder proposes sale of 60,492 shares Sentiment and the balance of points Rhea-AI Sentiment reads the wording of the document, how positive or negative its language is on a 1 to 5 scale. Thoma Bravo Co-Invest Opportunities XV-3, L.P., a 10% stockholder of SailPoint, Inc.
## FTNT +9.6%  Fortinet
- Wed 09 Dec | Yahoo Finance | Fortinet (FTNT) Jumps 10% Ahead of Business Updates Next Week
  https://finance.yahoo.com/markets/stocks/articles/fortinet-ftnt-jumps-10-ahead-052241877.html
  > (NASDAQ:FTNT) is one of the 10 Stocks Racking Up Massive Gains Despite Market Jitters.
- Wed 09 Dec | Startup Fortune | Fortinet stock jumps nearly 10% as even its bearish analysts raise their targets
  https://startupfortune.com/fortinet-stock-jumps-nearly-10-as-even-its-bearish-analysts-raise-their-targets/
  > If you bought Fortinet in January, you've more than doubled your money. The awkward part of this week's leg up is that the analysts paid to value the stock still put it below what you'd pay for a share today.
- Wed 09 Dec | NAI500 | Fortinet Shares Surge Nearly 10% on Analyst Target Raises and AI Cybersecurity Demand
  https://nai500.com/blog/2026/12/fortinet-shares-surge-nearly-10-on-analyst-target-raises-and-ai-cybersecurity-demand/
  > (FTNT) rallied sharply on Tuesday, closing 9.60% higher at $184.56 and lifting the company’s market capitalization to $123.72 billion. The stock gained as much as 10.5% during intraday trading, with total volume reaching 10.6 million shares — well above its 5.1 million average daily turnover.
- Wed 09 Dec | The Globe and Mail | Why Fortinet Stock Rallied on Tuesday
  https://www.theglobeandmail.com/investing/markets/stocks/FTNT-Q/pressreleases/9192593/why-fortinet-stock-rallied-on-tuesday/
  > - Two Wall Street analysts (belatedly) increased their price targets on Fortinet. - The cybersecurity specialist is one of several providers "particularly well positioned" to benefit from the need for more robust encryption standards. Shares of Fortinet (NASDAQ:FTNT) charged sharply higher on Tuesday, climbing as much as 10.5%.
## SMMT -10.4%  Summit Therapeutics
- Wed 09 Dec | Quantisnow | Drug chiefs talk their book, but two at Summit paid for it: ivonescimab, 2027
  https://www.quantisnow.com/desk/helen-okafor/helen-drug-chiefs-talk-their-book-but-two-at-summit-2026-12-08
  (page: did not load (403))
- Wed 09 Dec | Quantisnow | Summit falls 10.5% to $25.52 nine days after the HARMONi-3 squamous win
  https://www.quantisnow.com/desk/simone-laurent/simone-summit-falls-10-5-to-25-52-nine-days-2026-12-08
  (page: did not load (403))
- Wed 09 Dec | Business Wire | SMMT Investors Have Opportunity to Join Summit Therapeutics Inc. Fraud Investigation with SBS Law
  https://www.businesswire.com/news/home/20261208003483/en/SMMT-Investors-Have-Opportunity-to-Join-Summit-Therapeutics-Inc.-Fraud-Investigation-with-SBS-Law
  (page: did not load (403))
- Tue 08 Dec | TradingKey | Summit Therapeutics Inc Stock (SMMT) Moved Down by 10.00% on Dec 8: A Full Analysis
  https://www.tradingkey.com/news/market-movers/262340231-market-movers-smmt-20261208
  > Summit Therapeutics Inc Stock (SMMT) Moved Down by 10.00% on Dec 8: A Full Analysis Summit Therapeutics Inc (SMMT) moved down by 10.00%. The Pharmaceuticals & Medical Research sector is down by 0.04%.
## AZO -6.7%  AutoZone
- Wed 09 Dec | MEXC | Why Is AutoZone (AZO) Stock Down 7% Despite Beating Q1 2027 Earnings Estimates?
  https://www.mexc.com/crypto-pulse/article/why-is-autozone-azo-stock-down-7-despite-beating-q1-2027-earnings-estimates-199125
  (page: did not load (403))
- Wed 09 Dec | Quantisnow | AutoZone's board will add to the buyback before the February quarter closes
  https://www.quantisnow.com/desk/hiroshi-nakagawa/hiroshi-autozone-s-board-will-add-to-the-buyback-before-2026-12-08
  (page: did not load (403))
- Wed 09 Dec | GuruFocus | AutoZone (AZO)'s True Worth: A Complete Analysis of Its Market Value
  https://www.gurufocus.com/news/9245912/autozone-azos-true-worth-a-complete-analysis-of-its-market-value
  (page: did not load (403))
- Wed 09 Dec | TipRanks | AutoZone Earnings Call Highlights Growth and Investment
  https://www.tipranks.com/news/company-announcements/autozone-earnings-call-highlights-growth-and-investment
  (page: did not load (403))
## JKHY -6.5%  Jack Henry & Associates
- Wed 09 Dec | GuruFocus | Jack Henry & Associates (JKHY)'s True Worth: A Complete Analysis of Its Market Value
  https://www.gurufocus.com/news/9245914/jack-henry-associates-jkhys-true-worth-a-complete-analysis-of-its-market-value
  (page: did not load (403))
- Wed 09 Dec | GuruFocus | Is Jack Henry & Associates Inc (JKHY) a Bargain After 6.5% Drop? GF Value Says Undervalued
  https://www.gurufocus.com/news/9246088/is-jack-henry-associates-inc-jkhy-a-bargain-after-65-drop-gf-value-says-undervalued
  (page: did not load (403))
- Tue 08 Dec | MarketWatch | Jack Henry & Associates Inc. stock underperforms Tuesday when compared to competitors
  https://www.marketwatch.com/data-news/jack-henry-associates-inc-stock-underperforms-tuesday-when-compared-to-competitors-bd8afd0b-93c55e0d4fc2
  (page: did not load (401))
- Tue 08 Dec | TipRanks | Jack Henry CEO says quantum computing costs could get ‘propelled’ into 2027-28
  https://www.tipranks.com/news/the-fly/jack-henry-ceo-says-quantum-computing-costs-could-get-propelled-into-2027-28-thefly-news
  (page: did not load (403))
## PRAX -5.6%  Praxis Precision Medicines
- Wed 09 Dec | Investing.com Australia | Praxis Precision shares initiated at Outperform by William Blair on CNS drug prospects
  https://au.investing.com/news/stock-market-news/praxis-precision-shares-initiated-at-outperform-by-william-blair-on-cns-drug-prospects-93CH-4818465
  (page: did not load (403))
- Tue 08 Dec | Quiver Quantitative | Praxis Precision Medicines Falls as Traders Reposition Ahead of Key FDA Decisions
  https://www.quiverquant.com/news/Praxis+Precision+Medicines+Falls+as+Traders+Reposition+Ahead+of+Key+FDA+Decisions
  > Praxis Precision Medicines (PRAX) is down 5.6% today. Here is some analysis on what might have caused this price movement. Praxis is heading into two closely watched FDA decisions later this month and next month, so swings can be sharp as investors rebalance around binary regulatory risk.
## TOL -5.5%  Toll Brothers
- Wed 09 Dec | Yahoo Finance Singapore | Zacks Investment Ideas feature highlights: Toll Brothers
  https://sg.finance.yahoo.com/news/zacks-investment-ideas-feature-highlights-050200971.html
  > Chicago, IL – December 9, 2026 – Today, Zacks Investment Ideas feature highlights Toll Brothers TOL Buy the Dip in Toll Brothers Stock, or Is It Too Soon?
- Wed 09 Dec | finance.biggo.com | Toll Brothers Misses Estimates as High-Net-Worth Buyers Pull Back; Shares Fall 5.5%
  https://finance.biggo.com/news/e6501a2b-2767-478e-a208-251863b887b1
  (page: did not load (URLError))
- Tue 08 Dec | GuruFocus | Toll Brothers (TOL) Valuation Check: Is the Stock Fairly Priced After a 5.48% Drop?
  https://www.gurufocus.com/news/9246005/toll-brothers-tol-valuation-check-is-the-stock-fairly-priced-after-a-548-drop
  (page: did not load (403))
- Tue 08 Dec | TradingView | Toll Brothers, Inc. Stock 12‑Month Price Target Cut to $167, Implies 15% Upside
  https://www.tradingview.com/news/tradingview:671280cb7e851:0-toll-brothers-inc-stock-12-month-price-target-cut-to-167-implies-15-upside/
  > Stock 12‑Month Price Target Cut to $167, Implies 15% Upside Less than 1 min read - According to estimates from 17 analysts, Toll Brothers, Inc. stock's average price target has fallen from $168.76 to $167, with forecasts ranging from $118 to $195 per share
```

## Results to record (results_due.py)
- No new results waiting: every desk stock that reported in the period is recorded.
- lastResults written but set_results.py not run, so the P/E is still on the old quarter: TMGH, PHDC, SWDY, FWRY, HRHO, JUFO, ALCN, MFPC, EAST, EFIH, AMOC, SKPC, EFID.
- Already recorded: COMI, ABUK, ETEL, ORAS, CLHO, EMFD, BQDC, EGAL.

## Coming up (seven days)
- 2026-12-09 AVGO results (expected)
- 2026-12-10 COST results (expected)
- 2026-12-11 WMT dividend
- 2026-12-14 META dividend
- 2026-12-14 ORCL results (expected)

## Views
- judged wrong with no lesson yet: Egypt Aluminium returns to EGP 335–345 by end of December  <- write its `lesson`
    2026-11-09-egal-earnings: open -> wrong  (Egypt Aluminium closed at 289.29 on December 8, below the 290 that makes the call wrong.)

## Fair value
- Changed since the last run: CSAG +33% -> +30% (medium -> low); CLHO -43% -> -33% (low -> low).
- Figures to check before trusting (a P/E under 3 or upside above 80%): AMOC (P/E 4.3, +107%), MASR (P/E 4.4, +80%).
- In the ten cheapest or dearest with no note: ORWE, MCQE, EMFD, QNBE, MTIE, MHOT, EGCH, ZMID, AMIA, BINV, ARAB.

## Due today
- Nothing beyond the daily steps.

## News leads by stock (stock_news.py; all leads for stocks that moved 2% or more, three for the rest)
News leads for the last 2 days, 2026-12-09. Open each story before using it.
## COMI  (8 leads)
- Tue 08 Dec | Howl.Link | مصطفى عسل يتوج ببطولة هونج كونج للمرة الرابعة.. ويوجه رسالة شكر إلى CIB وهشام عز العرب وعمرو الجنايني
  https://t.co/XDKxZIZ3D8
  (page: only 0 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Tue 08 Dec | بوابة المصرف | CIB يطرح حساب توفير يوميًا بالدولار للمصريين بالخارج.. 3.5% سنويًا لأرصدة 100 ألف دولار فأكثر
  https://www.almasraf.news/cib-يطرح-حساب-توفير-يوميًا-بالدولار-للمص/
  > أعلن البنك التجاري الدولي CIB إتاحة حساب التوفير اليومي بالدولار الأمريكي لعملاء خدمة CIB Overseas. ويقدم الحساب عائدًا سنويًا متدرجًا يصل إلى 3.5%. ويستهدف الحساب عملاء CIB Overseas والمصريين المقيمين بالخارج. ويبدأ الحد الأدنى للرصيد المؤهل للحصول على العائد من 1,000 دولار أمريكي. 3.5 % سنويًا للأرصدة التي تبلغ 100 ألف دولار فأكثر
- Tue 08 Dec | شبكة تواصل الإخبارية | «الأهلي» و«CIB» يقودان تحالفًا مصرفيًا لتمويل مشروع حماية شاطئ شرق الإسكندرية
  https://twaslnews1.twaslnews.com/9100469/
  (page: did not load (403))
## TMGH  (8 leads)
- Wed 09 Dec | جريدة المال | عمر هشام طلعت مصطفى: والدي يتمتع بطموح بلا سقف ويهتم بأدق تفاصيل المشروعات مهما بلغت قيمتها
  https://almalnews.com/2152633/عمر-هشام-طلعت-مصطفى-والدي-يتمتع-بطموح/
  > أكد عمر هشام طلعت مصطفى، الرئيس التنفيذي لتطوير الأعمال بمجموعة طلعت مصطفى القابضة ورئيس الاتحاد المصري للجولف، أن أبرز ما يميز والده هشام طلعت مصطفى هو امتلاكه طموحًا بلا سقف، إلى جانب اهتمامه الشديد بأدق تفاصيل المشروعات، مهما بلغت أحجام استثماراتها.
- Wed 09 Dec | جريدة المال | عمر هشام طلعت مصطفى: الانتماء لعائلة كبيرة يفرض مسؤولية وضغوطًا نفسية لإثبات الذات
  https://almalnews.com/2152626/عمر-هشام-طلعت-مصطفى-الانتماء-لعائلة-كبيرة/
  > أكد عمر هشام طلعت مصطفى، الرئيس التنفيذي لتطوير الأعمال بمجموعة طلعت مصطفى القابضة ورئيس الاتحاد المصري للجولف، أن الانتماء إلى عائلة تحمل اسمًا بارزًا في قطاع الأعمال، يمثل سلاحًا ذا حدين، إذ يفرض على الفرد مسؤولية مضاعفة وضغوطًا نفسية كبيرة لإثبات قدراته وتحقيق إضافة حقيقية، بعيدًا عن الاعتماد على اسم العائلة.
- Tue 08 Dec | جريدة المال | «طلعت مصطفى»: دراسات الجدوى والأبحاث تحدد مواقع وأنشطة المراكز التجارية بمدينتي
  https://almalnews.com/2152628/«طلعت-مصطفى»-دراسات-الجدوى-والأبحاث-تحدد-مواقع/
  > كشف عمر هشام طلعت مصطفى، الرئيس التنفيذي لتطوير الأعمال بمجموعة طلعت مصطفى القابضة ورئيس الاتحاد المصري للجولف، عن اعتماد المجموعة على دراسات اقتصادية وبحوث متعمقة قبل البدء في تنفيذ المشروعات، لإعداد دراسات الجدوى وخطط الأعمال والمخططات الرئيسية (Master Plans)، بما يحدد طبيعة الأنشطة والخدمات ومواقعها داخل المدن.
## ETEL  (8 leads)
- Wed 09 Dec | Communications Today | Telecom Egypt expands subsea cable network with new 200-Km link
  https://www.communicationstoday.co.in/telecom-egypt-expands-subsea-cable-network-with-new-200-km-link/
  > Egypt’s Telecom Egypt has completed a new 200-kilometre subsea cable linking Sharm El-Sheikh and Ras Ghareb, expanding the country’s international telecommunications infrastructure and strengthening its position as a strategic digital connectivity hub linking Africa, Asia and Europe.
- Wed 09 Dec | TelecomLead | Telecom news: Telecom Egypt, MTN, Telkom, Neurovia AI, Al Jazeera Telecom
  https://telecomlead.com/news/telecom-news-telecom-egypt-mtn-telkom-neurovia-ai-al-jazeera-telecom-129051
  > The latest telecom news includes announcements on Telecom Egypt, MTN, Telkom, Neurovia AI, Al Jazeera Telecom, and others. Telecom Egypt Completes Two Landings of 200-km Subsea Cable, Expanding International Network
- Wed 09 Dec | آراب فاينانس | سعر سهم المصرية للاتصالات (ETEL) اليوم
  https://www.arabfinance.com/ar/home/companyprofile/ETEL
  (page: only 14 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## PHDC  (7 leads)
- Tue 08 Dec | آراب فاينانس | بالم هيلز للتعليم ترفع نسبتها في تعليم لخدمات الإدارة إلى 32.61%
  https://www.arabfinance.com/ar/news/21096
  (page: only 14 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Tue 08 Dec | www.youlyou.com | بالم هيلز للتعمير تعتزم تخفيض رأس المال المصدر لنحو 5.68 مليار جنيه
  https://www.youlyou.com/112824
  > 1- بالم هيلز تقترح تخفيض رأس المال المصدر من 5.719 مليار إلى 5.686 مليار جنيه. 2- التخفيض يستهدف إعدام 16.934 مليون سهم خزينة. 3- القيمة الاسمية للأسهم المقرر إعدامها تبلغ 33.868 مليون جنيه. 4- مجلس الإدارة وافق على تعديل المادتين 6 و7 من النظام الأساسي. [Figures on the page: nine months; attributable to shareholders. Check which one each figure is.]
- Tue 08 Dec | جريدة حابي | بالم هيلز توافق على تخفيض رأس المال المُصدر عبر إعدام أسهم خزينة
  https://hapijournal.com/2026/12/08/بالم-هيلز-توافق-على-تخفيض-رأس-المال-الم/
  > بالم هيلز توافق على تخفيض رأس المال المُصدر عبر إعدام أسهم خزينة مجلس الإدارة يوافق على تقديم مقترح للجمعية العامة غير العادية بشأن التخفيض رنا ممدوح _ قرر مجلس إدارة شركة بالم هيلز للتعمير تقديم مقترح للجمعية العامة غير العادية بشأن تخفيض رأس المال المُصدر من 5.719 مليار جنيه إلى 5.685 مليار جنيه.
## SWDY  (4 leads)
- Wed 09 Dec | Billionaires.Africa | Egyptian tycoon Ahmed ElSewedy's group signs phosphate deal for $500 million fertilizer plant
  https://www.billionaires.africa/2026/12/09/egyptian-tycoon-ahmed-elsewedys-group-signs-phosphate-deal-for-500-million-fertilizer-plant/
  > Elsewedy Capital Investment Group, the investment arm of Egyptian tycoon Ahmed El-Sewedy's family, signed an agreement with two state mining bodies and the International Finance Corp. to supply phosphate rock to a planned $500 million fertilizer plant in the Suez Canal Economic Zone.
- Tue 08 Dec | صحيفة سويفت نيوز | السويدي إليكتريك السعودية تعزز قدراتها التصنيعية المتقدمة وتضيف ملحقات كابلات الجهد العالي 220 كيلوفولت إلى إنتاجها المحلي لأول مرة
  https://swiftnewz.com/archives/794077
  (page: did not load (403))
- Mon 07 Dec | Billionaires.Africa | Billionaire Ahmed Elsewedy's company opens Saudi 220kV line
  https://www.billionaires.africa/2026/12/07/egyptian-billionaire-ahmed-elsewedys-elsewedy-electric-starts-making-220kv-cable-parts-in-saudi/
  > Elsewedy Electric, the Cairo-listed cable and power equipment maker run by Egyptian billionaire Ahmed Elsewedy, has started producing high-voltage cable accessories rated up to 220 kilovolts in Saudi Arabia. The company's Saudi unit, Elsewedy Electric KSA, said in a statement on Dec.
## ORAS  (8 leads)
- Wed 09 Dec | ايكونومي بلس | خاص - «أوراسكوم كونستراكشون» تتفاوض على تعويضات خليجية.. طرح 10 شركات بالبورصة في 2027.. خاص: التضخم في مصر.. استقرار أم ارتفاع؟
  https://economyplusme.com/ar/news/34725
  > خاص - «أوراسكوم كونستراكشون» تتفاوض على تعويضات خليجية.. طرح 10 شركات بالبورصة في 2027.. مصر تخطط لطرح 10 شركات بالبورصة المصرية خلال 2027 "المالية" تسعى لجمع 44 مليار جنيه من إصلاحات تسعير المعاملات والضرائب الدولية "البترول" تسند 27 قطاعًا للتنقيب عن الذهب والفوسفات إلى 11 شركة [Figures on the page: unaudited or preliminary; first half; one quarter. Check which one each figure is.]
- Wed 09 Dec | Wisevoter | Orascom Construction Distributes 97.2 Million New Shares to OCI Shareholders After Abu Dhabi Listing
  https://wisevoter.com/world/2026/12/09/orascom-construction-distributes-new-shares-oci
  > Orascom Construction Distributes 97.2 Million New Shares to OCI Shareholders After Abu Dhabi Listing Shares for investors who have not completed the required documentation remain with the Abu Dhabi Central Securities Depository until those procedures are finished. 8, 2026, 7:35 p.m.
- Tue 08 Dec | مباشر | أوراسكوم كونستراكشون (ORAS) - التحليل الأساسي | مباشر
  https://www.mubasher.info/markets/EGX/stocks/ORAS/fundamental-analysis
  (page: only 3 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## FWRY  (1 leads)
- Tue 08 Dec | آراب فاينانس | سعر سهم فوري لتكنولوجيا البنوك والمدفوعات الالكترونية (FWRY) اليوم
  https://www.arabfinance.com/ar/home/companyprofile/fwry
  (page: only 17 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## ABUK  (4 leads)
- Wed 09 Dec | ad-hoc-news.de | Abu Qir Fertilizers stock faces preliminary MOPCO merger study
  https://www.ad-hoc-news.de/boerse/news/nebenwerte/abu-qir-fertilizers-stock-faces-preliminary-mopco-merger-study/70658787
  > Egypt is studying a possible combination of Abu Qir Fertilizers and Misr Fertilizers Production Company, known as MOPCO, after comments by Assistant Prime Minister Hashem El-Sayed on December 1. Ahram Online reported the development on December 2.
- Tue 08 Dec | شبكة تواصل الإخبارية | مباشر | هاني جنينة: دمج "موبكو" و"أبوقير للأسمدة" قد يخفض تكلفة دعم الصناعة
  https://twaslnews1.twaslnews.com/9131597/
  (page: did not load (403))
- Mon 07 Dec | Mubasher | هاني جنينة: دمج "موبكو" و"أبوقير للأسمدة" قد يخفض تكلفة دعم الصناعة
  https://www.mubasher.info/news/21591578/هاني-جنينة-دمج-موبكو-و-أبوقير-للأسمدة-قد-يخفض-تكلفة-دعم-الصناعة
  > القاهرة - مباشر: قال رئيس قطاع البحوث في شركة "الأهلي فاروس"، هاني جنينة، إن دمج شركتي "موبكو" و"أبوقير للأسمدة" قد يسهم في خفض تكلفة دعم صناعة الأسمدة على الموازنة المصرية.
- Mon 07 Dec | آراب فاينانس | %11.89 نموًا بأرباح أبوقير للأسمدة بنهاية 2024
  https://www.arabfinance.com/ar/news/22403
  (page: only 10 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## HRHO  (2 leads)
- Tue 08 Dec | www.marketscreener.com | EFG-Hermes Brokerage Boosts Bahri's PT, Affirms Buy Rating
  https://www.marketscreener.com/news/efg-hermes-brokerage-boosts-bahri-s-pt-affirms-buy-rating-ce7850dadb8ff423
  (page: did not load (403))
- Tue 08 Dec | www.marketscreener.com | EFG-Hermes Brokerage Boosts Adnoc Logistics & Services' PT, Keeps at Buy
  https://www.marketscreener.com/news/efg-hermes-brokerage-boosts-adnoc-logistics-services-pt-keeps-at-buy-ce7850dadb8cff25
  (page: did not load (403))
## CLHO  (8 leads)
- Mon 07 Dec | ايكونومي بلس | أرباح "مستشفى كليوباترا" تتراجع 6.3% خلال الربع الثالث بضغط من مصروفات التمويل
  https://economyplusme.com/ar/news/34684
  > أرباح "مستشفى كليوباترا" تتراجع 6.3% خلال الربع الثالث بضغط من مصروفات التمويل تراجع صافي أرباح شركة "مستشفى كليوباترا" خلال الربع الثالث بنحو 6.3% على أساس سنوي ليسجل نحو 252.02 مليون جنيه، مقابل 268.96 مليون جنيه في الربع المقارن من العام الماضي، وفقا للقوائم المالية المجمعة للشركة المعلن عنها اليوم. [Figures on the page: consolidated; nine months; one quarter. Check which one each figure is.]
- Mon 07 Dec | أموال الغد | أرباح «مستشفى كليوباترا» تتراجع 23% إلى 647.8 مليون جنيه خلال 9 أشهر رغم نمو الإيرادات 31.5%
  https://amwalalghad.com/2026/12/07/أرباح-مستشفى-كليوباترا-تتراجع-23-إلى-647-8/
  > أظهرت القوائم المالية المجمعة لشركة «مستشفى كليوباترا» تراجع صافي أرباحها خلال أول 9 أشهر من عام 2026 بنسبة 23% على أساس سنوي، رغم ارتفاع الإيرادات بنسبة 31.55%. [Figures on the page: standalone; consolidated; nine months; one quarter. Check which one each figure is.]
- Mon 07 Dec | مانكيش نت | تراجع صافي أرباح مستشفى كليوباترا إلى 647.80 مليون جنيه في 2026
  https://mangish.net/تراجع-صافي-أرباح-مستشفى-كليوباترا-إلى-64/
  > مستشفى كليوباترا شهدت خلال أول تسعة أشهر من العام الحالي تراجعاً في صافي أرباحها بنسبة 23% مقارنة بنفس الفترة من العام الماضي، بالرغم من ارتفاع الإيرادات. [Figures on the page: standalone; consolidated; nine months; one quarter. Check which one each figure is.]
- Mon 07 Dec | شبكة تواصل الإخبارية | أرباح “كليوباترا” تتراجع 22% إلى 647.7 مليون جنيه خلال 9 أشهر
  https://twaslnews1.twaslnews.com/9024402/
  (page: did not load (403))
- Mon 07 Dec | شبكة تواصل الإخبارية | أرباح كليوباترا تتراجع 22.8% رغم نمو الإيرادات 31.6%.. والحديد والصلب تقفز 159.5%
  https://twaslnews1.twaslnews.com/9024311/
- Mon 07 Dec | الجريدة العقارية | 647.80 مليون جنيه.. تراجع صافي أرباح مستشفى كليوباترا خلال أول 9 أشهر في 2026
  https://www.aleqaria.com.eg/post/details/361016/مستشفى-كليوباترا
- Mon 07 Dec | جريدة المال | أرباح مستشفى كليوباترا تتراجع إلى 647.80 مليون جنيه خلال 9 أشهر رغم نمو الإيرادات
  https://almalnews.com/2152085/أرباح-مستشفى-كليوباترا-تتراجع-إلى-647-80/
- Mon 07 Dec | عالم المال | مستشفى كليوباترا تسجل 647.8 مليون جنيه أرباحًا مجمعة خلال 9 أشهر
  https://alamalmal.net/article/945134/مستشفى-كليوباترا-تسجل-647-8-مليون-جنيه
## JUFO  (7 leads)
- Tue 08 Dec | مباشر | جهينة (JUFO) - حركة السعر | مباشر
  https://www.mubasher.info/markets/EGX/stocks/JUFO/price-movement
  (page: only 2 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Tue 08 Dec | اليوم السابع | وادى دجلة يتقدم على طلائع الجيش بهدف «جهينة» في الشوط الأول
  https://www.youm7.com/story/2026/12/8/وادى-دجلة-يتقدم-على-طلائع-الجيش-بهدف-«جهينة»-في-الشوط/7648101
  > أنتهى الشوط الأول بين وادي دجلة و طلائع الجيش، بالتعادل الإيجابي 1-1، في المباراة التي تجمع الفريقين، اليوم، الثلاثاء، ضمن منافسات الجولة العاشرة من بطولة الدوري الممتاز. وجاء هدف دجلة في الدقيقة 11عن طريق محمد سعيد جهينة، بينما جاء تعادل الطلائع عن طريق إسلام محارب فى الدقيقة الثانية من الوقت المحتسب بدل الضائع.
- Tue 08 Dec | كورة بلس | محمد سعيد جهينة يُسجل هدف وادي دجلة الأول في شباك فريق طلائع الجيش
  https://koraplus.com/video/140373/محمد-سعيد-جهينة-يُسجل-هدف-وادي-دجلة-الأول-في-شباك
  (page: only 25 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## MFPC  (7 leads)
- Wed 09 Dec | ad-hoc-news.de | Abu Qir Fertilizers stock faces preliminary MOPCO merger study
  https://www.ad-hoc-news.de/boerse/news/nebenwerte/abu-qir-fertilizers-stock-faces-preliminary-mopco-merger-study/70658787
  > Egypt is studying a possible combination of Abu Qir Fertilizers and Misr Fertilizers Production Company, known as MOPCO, after comments by Assistant Prime Minister Hashem El-Sayed on December 1. Ahram Online reported the development on December 2.
- Tue 08 Dec | شبكة تواصل الإخبارية | مباشر | هاني جنينة: دمج "موبكو" و"أبوقير للأسمدة" قد يخفض تكلفة دعم الصناعة
  https://twaslnews1.twaslnews.com/9131597/
  (page: did not load (403))
- Tue 08 Dec | عالم المال | استثمارات سعودية وإماراتية تقترب من 44% في موبكو وأبو قير.. من يرسم خريطة الكيان الجديد؟
  https://alamalmal.net/article/945278/استثمارات-سعودية-وإماراتية-تقترب-من-44-في
  > لا تتوقف تداعيات دراسة دمج شركتي مصر لإنتاج الأسمدة «موبكو» وأبو قير للأسمدة عند تكوين كيان صناعي أكبر قادر على تعزيز تنافسيته التصديرية، وإنما تمتد إلى إعادة رسم خريطة الملكية وتوزيع القيمة الاقتصادية بين مساهمي الشركتين، خاصة مع وجود مساهمين سعوديين وإماراتيين بحصص مؤثرة في كلتيهما، وهو ما يفتح تساؤلات حول شكل الملكية ونسب تبادل ... [Figures on the page: consolidated; unaudited or preliminary. Check which one each figure is.]
## EAST  (2 leads)
- Tue 08 Dec | بوابة بلوم | الشرقية إيسترن تتلقى عرضًا إماراتيًا لتطوير أرض المقر القديم بالجيزة
  https://bloom-gate.com/النشرة-العقارية/الشرقية-للدخان-تتلقى-عرضًا-إماراتيًا/
  > الشرقية إيسترن تتلقى عرضًا إماراتيًا لتطوير أرض المقر القديم بالجيزة
- Tue 08 Dec | آراب فاينانس | الشرقية للدخان تعلن تعليق خطط إنتاج التبغ المسخن
  https://www.arabfinance.com/ar/news/5188
  (page: only 11 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## EMFD  (2 leads)
- Tue 08 Dec | مباشر | إعمار مصر (EMFD) - حركة السعر | مباشر
  https://www.mubasher.info/markets/EGX/stocks/EMFD/price-movement
  (page: only 3 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Tue 08 Dec | مباشر | إعمار مصر (EMFD) - التحليل الأساسي | مباشر
  https://www.mubasher.info/markets/EGX/stocks/EMFD/fundamental-analysis
  (page: only 3 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## BQDC  (8 leads)
- Tue 08 Dec | شبكة تواصل الإخبارية | شهادات بنك القاهرة 2026.. عائد يصل إلى 19.75% على شهادة بريمو والحد الأدنى 1000 جنيه
  https://twaslnews1.twaslnews.com/9142423/
  (page: did not load (403))
- Tue 08 Dec | Mubasher | بنك القاهرة (BQDC) - التقارير | مباشر
  https://www.mubasher.info/markets/EGX/stocks/BQDC/company-profile/reports
  (page: only 3 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Tue 08 Dec | مباشر | بنك القاهرة (BQDC) - بيانات الشركة | مباشر
  https://www.mubasher.info/markets/EGX/stocks/BQDC/company-profile
  (page: only 3 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## EGAL  (1 leads)
- Mon 07 Dec | آراب فاينانس | مصر للألومنيوم توضح حقيقة طرح حصة إضافية في البورصة
  https://www.arabfinance.com/ar/news/18481
  (page: only 12 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## AMOC  (3 leads)
- Wed 09 Dec | آراب فاينانس | سعر سهم الاسكندرية للزيوت المعدنية (AMOC) اليوم
  https://www.arabfinance.com/ar/home/companyprofile/amoc
  (page: only 15 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Mon 07 Dec | عالم الطاقة | أموك تشارك مؤتمر المواد ببحث علمي حول استرجاع المعادن وخفض البصمة الكربونية بالصناعات البترولية
  https://www.alamaltaqa.com/52401
  > أموك تشارك مؤتمر المواد ببحث علمي حول استرجاع المعادن وخفض البصمة الكربونية بالصناعات البترولية في إطار حرصها على دعم البحث العلمي وتطبيق مفاهيم الاستدامة في الصناعة البترولية شاركت شركة الإسكندرية للزيوت المعدنية «أموك» في فعاليات المؤتمر العربي الدولي السادس والعشرين لعلوم المواد والذي استضافته جامعة الإسكندرية خلال الفترة من 6 إلى 8 ديسمبر 2026.
- Mon 07 Dec | المستقبل اليوم | أموك تطرح رؤيتها لاسترجاع المعادن من المحفزات المستهلكة وخفض البصمة الكربونية
  https://www.elmostqpalelyuom.com/39320
  > أموك تطرح رؤيتها لاسترجاع المعادن من المحفزات المستهلكة وخفض البصمة الكربونية شاركت شركة الإسكندرية للزيوت المعدنية «أموك» في المؤتمر العربي الدولي السادس والعشرين لعلوم المواد، ببحث يناقش استرجاع المعادن من العوامل الحفازة المستهلكة، ودور هذه العملية في تحسين كفاءة استخدام الموارد وخفض البصمات الكربونية والمادية والمائية للصناعات البترولية.
## SKPC  (2 leads)
- Wed 09 Dec | آراب فاينانس | سعر سهم سيدى كرير للبتروكيماويات - سيدبك (SKPC) اليوم
  https://www.arabfinance.com/ar/home/companyprofile/skpc
  (page: only 17 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Tue 08 Dec | Yakın Doğu Haber | The Saudi regime returns to oil loadings from Sidi Kerir Port · Near East News
  https://ydh.com.tr/en/d/48385/the-saudi-regime-returns-to-oil-loadings-from-sidi-kerir-port
  > The Saudi regime returns to oil loadings from Sidi Kerir Port The Saudi regime's resumption of crude oil loadings from Sidi Kerir Port in Egypt, a key hub for oil shipments to Europe, may ease the supply shortage faced by European refineries.
## EFID  (7 leads)
- Tue 08 Dec | مقالات نيوز - | أسعار الأسهم القيادية بالبورصة اليوم.. صعود إيديتا وإيسترن كومباني وطلعت مصطفى
  https://ar.mqalat.nl/53126/
  > 1- إيديتا تتصدر الأسهم القيادية الصاعدة بارتفاع 2.93% إلى 21.41 جنيه 2- أموك تسجل أكبر تراجع بين الأسهم القيادية بنسبة 4.01% إلى 11.50 جنيه 3- طلعت مصطفى تتصدر قيم التداول بنحو 615.1 مليون جنيه 4- القلعة للاستثمارات المالية تتصدر كميات التداول بنحو 57.99 مليون سهم 5- أبوقير للأسمدة تتراجع 3.64% لتغلق عند 68.25 جنيه
- Tue 08 Dec | أصول مصر | بعد 9 سنوات من الشراكة.. «إيديتا» ترفع حصتها بالمغرب إلى 99%
  https://www.osoulmisrmagazine.com/454368
  > بعد 9 سنوات من الشراكة.. «إيديتا» ترفع حصتها بالمغرب إلى 99% عززت شركة إيديتا للصناعات الغذائية استثماراتها في السوق المغربية، بعدما استحوذت من خلال إحدى شركاتها التابعة على حصة مجموعة «ديسلوج» المغربية في شركة إيديتا للصناعات الغذائية المغرب، والبالغة 20.35%، لترتفع ملكية المجموعة في الشركة التابعة إلى 99.02%. شراكة بدأت في 2017
- Mon 07 Dec | Attasiaa | إيديتا للصناعات الغذائية تستحوذ على حصة ديسلوغ وترفع ملكيتها في فرعها المغربي إلى 99.02%
  https://www.attasiaa.com/إيديتا-للصناعات-الغذائية/
  > عززت مجموعة إيديتا للصناعات الغذائية المصرية حضورها الاستثماري بالمغرب، بعدما استحوذت، عبر إحدى الشركات التابعة لها، على حصة مجموعة «ديسلوغ» المغربية في شركة «إيديتا للصناعات الغذائية المغرب»، والبالغة 20.35 في المائة، لترفع بذلك نسبة مساهمتها في رأسمال فرعها بالمملكة إلى 99.02 في المائة.
- Mon 07 Dec | 24saa.com | "إيديتا" المصرية تستحوذ على حصة "ديسلوغ" في فرعها المغربي
  https://24saa.com/إيديتا-المصرية-تستحوذ-على-حصة-ديسلوغ/
  > 24 ساعة – متابعة أنهت مجموعة “ديسلوغ” المغربية شراكتها في شركة “إيديتا للصناعات الغذائية المغرب” عقب تفويت حصتها البالغة 20.35 في المائة إلى شركة تابعة للمجموعة المصرية “إيديتا”، لترفع هذه الأخيرة نسبة مساهمتها في فرعها المغربي إلى 99.02 في المائة.
- Mon 07 Dec | Billionaires.Africa | Egyptian snack tycoon Hani Berzi's Edita buys out Moroccan partner to own 99%
  https://www.billionaires.africa/2026/12/07/egyptian-snack-tycoon-hani-berzis-edita-buys-out-moroccan-partner-to-own-99/
- Mon 07 Dec | Morocco World News | Egypt’s Edita Raises Morocco Stake to 99% After Buying Dislog Group’s Share
  https://www.moroccoworldnews.com/2026/12/349888/egypts-edita-raises-morocco-stake-to-99-after-buying-dislog-groups-share/
- Mon 07 Dec | المغرب الآن | زِيلا كابيتال مستشاراً مالياً لكل من مجموعة ديسلوج وشركة إيديتا للصناعات الغذائية في إتمام صفقة بيع حصة ديسلوج البالغة 20% في شركة إيديتا للصناعات الغذائية المغرب – المغرب الآن
  https://alaan.ma/?p=93648
## AAPL  (8 leads)
- Wed 09 Dec | Yahoo Finance | NVDA Stock Could Follow Apple’s Playbook, Gene Munster Says — Even 85% Sales Growth May Not Ease 2028 Fears
  https://finance.yahoo.com/markets/stocks/articles/nvda-stock-could-apple-playbook-072649981.html
  > NVDA Stock Could Follow Apple’s Playbook, Gene Munster Says — Even 85% Sales Growth May Not Ease 2028 Fears - He said Apple rose from 12 to 35 times earnings as investors learned to count on repeat iPhone buyers.
- Wed 09 Dec | TradingView | Zacks Value Investor Highlights: Berkshire Hathaway, and Apple
  https://www.tradingview.com/news/zacks:48d34f5b9094b:0-zacks-value-investor-highlights-berkshire-hathaway-and-apple/
  > Zacks Value Investor Highlights: Berkshire Hathaway, and Apple Chicago, IL – December 9, 2026 – Zacks Value Investor is a podcast hosted weekly by Zacks Stock Strategist Tracey Ryniec. To listen to the podcast, click here: https://www.zacks.com/stock/news/3041825/top-investing-lessons-learned-from-warren-buffett ) Welcome to Episode #462 of the Value Investor Podcast. - (0:20) - The Legacy of Warren Buffett
- Wed 09 Dec | BigGo Finance | Cloudflare Denies Widespread Outage as Apple Services Briefly Falter, NET Stock Slides 4%
  https://finance.biggo.com/news/ebe9a43e-9b15-4ec0-ae8f-8c661f7816de
  (page: did not load (URLError))
## MSFT  (8 leads)
- Wed 09 Dec | Yahoo Finance | The Zacks Analyst Blog Highlights Microsoft, McDonald's, Parker-Hannifin and Stratus
  https://finance.yahoo.com/markets/stocks/articles/zacks-analyst-blog-highlights-microsoft-055900959.html
  > Chicago, IL – December 9, 2026 – Zacks.com announces the list of stocks featured in the Analyst Blog. Every day the Zacks Equity Research analysts discuss the latest news and events impacting stocks and the financial markets. Stocks recently featured in the blog include: Microsoft Corp. Top Analyst Reports for Microsoft, McDonald's and Parker-Hannifin [Figures on the page: first half; one quarter. Check which one each figure is.]
- Wed 09 Dec | Investing.com UK | Form 4 Microsoft Corporation: Charles W. Scharf (Director) For: 7 December
  https://uk.investing.com/news/stock-market-news/form-4-microsoft-corporation-charles-w-scharf-director-for-7-december-93CH-5026300
  (page: did not load (403))
- Wed 09 Dec | Investing.com South Africa | Form 4 Microsoft Corporation: Hugh F. Johnston (Director) For: 7 December By Investing.com
  https://za.investing.com/news/stock-market-news/form-4-microsoft-corporation-hugh-f-johnston-director-for-7-december-93CH-4618480
  (page: did not load (403))
- Wed 09 Dec | Investing.com South Africa | Form 4 Microsoft Corporation: Sandra E. Peterson (Director) For: 7 December By Investing.com
  https://za.investing.com/news/stock-market-news/form-4-microsoft-corporation-sandra-e-peterson-director-for-7-december-93CH-4618501
  (page: did not load (403))
- Wed 09 Dec | BeInCrypto | Microsoft Stock Jumps After the US Open: A 5-Point Proposal from Brad Smith Says Why
  https://beincrypto.com/why-microsoft-stock-jumped-brad-smith/
- Wed 09 Dec | Gotrade | Microsoft Stock (MSFT) Rises 4.0% After AI Safety Proposal (Dec 8)
  https://www.heygotrade.com/en/news/microsoft-msft-stock-news-december-9-2026/
- Wed 09 Dec | Investing.com Australia | Form 4 Microsoft Corporation: John D. Rainey (Director) For: 7 December
  https://au.investing.com/news/stock-market-news/form-4-microsoft-corporation-john-d-rainey-director-for-7-december-93CH-4822484
- Wed 09 Dec | Investing.com Australia | Form 4 Microsoft Corporation: Mark Mason (Director) For: 7 December By Investing.com
  https://au.investing.com/news/stock-market-news/form-4-microsoft-corporation-mark-mason-director-for-7-december-93CH-4822480
## NVDA  (8 leads)
- Wed 09 Dec | Yahoo Finance | Asian shares dip on tech losses as Nvidia, Fed jitters weigh
  https://finance.yahoo.com/markets/world-indices/articles/asian-shares-dip-tech-losses-022918521.html
  > HONG KONG, Dec 9 (Reuters) - Asian stock markets edged lower on Wednesday as worries around Nvidia and the AI spending boom overshadowed a modest Wall Street rebound ahead of a Federal Reserve decision on ‌interest rates.
- Wed 09 Dec | The Globe and Mail | Jensen Huang Is Back at Nvidia. These Stocks Could Be Surprise Winners.
  https://www.theglobeandmail.com/investing/markets/stocks/LLY/pressreleases/9199671/jensen-huang-is-back-at-nvidia-these-stocks-could-be-surprise-winners/
  > - Jensen Huang returned to Nvidia as the CEO on Nov. - The stock price climbed 31% in a single day on the news. When Jensen Huang returned to the CEO role at Nvidia(NASDAQ:NVDA), the stock price rose approximately 31%, from a closing price of $125.53 on Nov.
- Wed 09 Dec | TradingView | NVDA: Nvidia Stock Slips Below $130 as Critical SEC Filing Deadline Arrives
  https://www.tradingview.com/news/tradingview:92c435a31094b:0-nvda-nvidia-stock-slips-below-130-as-critical-sec-filing-deadline-arrives/
  > NVDA: Nvidia Stock Slips Below $130 as Critical SEC Filing Deadline Arrives - Nvidia slips below $130 📋 A deadline Nvidia can't afford to miss - Nvidia stock NVDA slipped 0.8% on Tuesday to close at $129.86, extending its losing streak to five sessions despite a broader technology stock recovery.
## AMZN  (8 leads)
- Wed 09 Dec | Simply Wall St | What Amazon Fresh Grocery Expansion Means For Amazon Shares
  https://simplywall.st/stocks/us/retail/nasdaq-amzn/amazoncom/news/what-amazon-fresh-grocery-expansion-means-for-amazon-shares
  > - Amazon announced that its fresh Same-Day Delivery grocery service now reaches more than 3,000 U.S. cities and towns, with expanded product selection, flexible 1 to 3 hour delivery windows, and app features such as a dedicated Grocery tab, shared household lists, and order tracking.
- Wed 09 Dec | Oninvest | A TD Cowen analyst named Amazon the top pick among internet companies for 2027
  https://en.oninvest.com/article/a-td-cowen-analyst-named-amazon-the-top-pick-among-internet-companies-for-2027
  > A TD Cowen analyst named Amazon the top pick among internet companies for 2027 According to TD Cowen, Amazon stock is the best investment opportunity among internet companies / Photo: bluestork / Shutterstock.com TD Cowen named Amazon the top pick for 2027 among the largest internet companies, according to MarketWatch.
- Wed 09 Dec | Gotrade | Amazon Stock (AMZN) Rises 1.6% After Stifel Starts Coverage (Dec 8)
  https://www.heygotrade.com/en/news/amazon-amzn-stock-news-december-9-2026/
  > AI-powered contentSome parts of this article are powered by AI. - Amazon (AMZN) closed at $259.43 on December 8, 2026, up 1.63%, ahead of the 0.86% rise in QQQ (Nasdaq-100 ETF). - The stock ended 9.67% below its 52-week high, on volume 37.97% below its average.
## GOOGL  (8 leads)
- Wed 09 Dec | ad-hoc-news.de | Alphabet stock trades at EUR 260.00, down 0.73% before Xetra
  https://www.ad-hoc-news.de/boerse/news/vorboerse/alphabet-stock-trades-at-eur-260-00-down-0-73-prozent-before-xetra/70659367
  > Alphabet highlights Gemini and Maps among its products. On Xetra, the stock closed at EUR 261.90 on Tuesday, December 8, 2026. Alphabet's Pre-Xetra Market Signal
- Wed 09 Dec | ad-hoc-news.de | Alphabet's Encryption Retreat, Classroom Lawsuit and Nano Banana 3 Rollout Collide With a $17 Billio
  https://www.ad-hoc-news.de/boerse/news/unternehmensnachrichten/alphabet-s-encryption-retreat-classroom-lawsuit-and-nano-banana-3-rollout-collide-with-a-17-billion/70659015
  > Stifel launched coverage of Alphabet on Tuesday with a "Hold" rating and a $300 price target, giving investors a fresh benchmark just as the company juggles a security retreat, a parental lawsuit and a global product push. The stock slipped 1.1% on Tradegate to close at €261.65. Google and Mozilla Step Back From P-256
- Wed 09 Dec | ad-hoc-news.de | Stifel Opens Alphabet Coverage at Hold as Google Unwraps Nano Banana 3 and a $17 Billion Georgia Cam
  https://www.ad-hoc-news.de/boerse/news/unternehmensnachrichten/stifel-opens-alphabet-coverage-at-hold-as-google-unwraps-nano-banana-3-and-a-17-billion-georgia/70658801
  > Stifel initiated coverage of Alphabet with a "Hold" rating, giving investors a neutral starting point just as the company ramps up a global rollout of its newest image model and deepens its infrastructure bet in the US South. The stock slipped 1.1% in Tradegate trading on the day of the call.
## META  (8 leads)
- Wed 09 Dec | TIKR.com | Musk Says AI Will Be “Very Good at Succeeding in the Attention Economy.” So Where Does That Leave Netflix and Meta?
  https://www.tikr.com/blog/musk-says-ai-will-be-very-good-at-succeeding-in-the-attention-economy-so-where-does-that-leave-netflix-and-meta
  > - Elon Musk said AI superintelligence will be “very good at succeeding in the attention economy,” as SpaceX’s Grok Imagine passed Alphabet’s Veo 3.1 on an AI video leaderboard. - Meta is better placed than Netflix, since its feeds show whatever holds attention. [Figures on the page: first half; one quarter. Check which one each figure is.]
- Wed 09 Dec | TradingView | Cathie Wood’s ARK Invest Loads Up On This Nuclear Energy Stock Even As It Offloads NVDA, META, CRWD, NET, PLTR
  https://www.tradingview.com/news/stocktwits:b6b7cee8b094b:0-cathie-wood-s-ark-invest-loads-up-on-this-nuclear-energy-stock-even-as-it-offloads-nvda-meta-crwd-net-pltr/
  > Cathie Wood’s ARK Invest Loads Up On This Nuclear Energy Stock Even As It Offloads NVDA, META, CRWD, NET, PLTR - Through the ARK Innovation ETF, the firm sold 3,982 shares in Meta Platforms worth $2.6 million.
- Wed 09 Dec | Investing.com | Meta board ends Bosworth’s officer status, CTO role unchanged By Reuters
  https://www.investing.com/news/stock-market-news/meta-board-ends-bosworths-officer-status-retains-as-cto-5074895
  (page: did not load (403))
## TSLA  (8 leads)
- Wed 09 Dec | Benzinga | Gary Black Cites Warren Buffett Advice to Explain Tesla-SpaceX Merger Failure, Rejects Musk ‘Hater’ Label
  https://www.benzinga.com/markets/tech/26/12/63982019/gary-black-cites-warren-buffett-advice-to-explain-tesla-spacex-merger-failure-rejects-musk-hater-label-i-cant-make-the-math-work
  (page: did not load (403))
- Wed 09 Dec | The Daily Upside | Tesla Has to Sell Its Roadmap Without SpaceX
  https://www.thedailyupside.com/industries/electric-vehicles/tesla-has-to-sell-its-roadmap-without-spacex/
  > Tesla Has to Sell Its Roadmap Without SpaceX The two companies said Monday they simply couldn’t agree on Tesla’s valuation and were leaving the negotiating table. Two of Elon Musk’s kids just can’t get along, and by that we mean Tesla and SpaceX.
- Wed 09 Dec | Yahoo Finance | The SpaceX and Tesla Merger Is Dead. Here's Why SpaceX Is Better Off by Itself in 2027.
  https://finance.yahoo.com/markets/stocks/articles/spacex-tesla-merger-dead-heres-034102131.html
  > Space Exploration Technologies (NASDAQ:SPCX) is having an odd end to 2026. Investors were excited by rumors that a merger with Tesla (NASDAQ:TSLA) could happen soon, but those talks have now been terminated.
## JPM  (8 leads)
- Wed 09 Dec | TradingView | REG - JPMorgan China G&I - Final Results
  https://www.tradingview.com/news/reuters.com,2026-12-09:newsml_RSI4426Ga:0-reg-jpmorgan-china-g-i-final-results/
  > REG - JPMorgan China G&I - Final Results RNS Number : 4426G  JPMorgan China Growth & Income PLC  09 December 2026 JPMORGAN CHINA GROWTH & INCOME PLC FINAL RESULTS FOR THE YEAR ENDED 30th SEPTEMBER 2026 Legal Entity Identifier: 549300S8M91P5FYONY25 Information disclosed in accordance with the DTR 4.1.3
- Wed 09 Dec | UA.NEWS | JPMorgan Chase and Goldman Sachs chiefs to attend White House AI meeting — CNBC
  https://ua.news/en/dovkolo-svitu/ochilniki-bankiv-jpmorgan-chase-i-goldman-sachs-vidvidaiut-zustrich-shchodo-shi-u-bilomu-domi-cnbc
  > JPMorgan Chase and Goldman Sachs chiefs to attend White House AI meeting — CNBC JPMorgan Chase CEO Jamie Dimon, Goldman Sachs CEO David Solomon and IBM CEO Arvind Krishna are set to take part in a White House roundtable in the United States on artificial intelligence and critical infrastructure security.
- Wed 09 Dec | Banking Dive | Ex-House speaker Paul Ryan joins JPMorgan’s board
  https://www.bankingdive.com/news/former-house-speaker-paul-ryan-joins-jpmorgan-board-risk-committee/876705/
  (page: did not load (403))
## XOM  (8 leads)
- Wed 09 Dec | Oil & Gas Middle East | ExxonMobil weighs exit from Indonesia’s Cepu block as Banyu Urip output falls to 98,000 bpd
  https://www.oilandgasmiddleeast.com/news/cepu-block-exxonmobil-exit
  (page: did not load (405))
- Wed 09 Dec | The Jakarta Post | ExxonMobil signals Cepu Block exit, Pertamina eyes shares takeover: SKK Migas - Companies
  https://www.thejakartapost.com/business/2026/12/09/exxonmobil-signals-cepu-block-exit-pertamina-eyes-shares-takeover
  > Pertamina has signaled readiness to take over ExxonMobil's shares in the Cepu Block amid the oil major's planned divestment, and that it would continue coordinating with various stakeholders to ensure its optimal development.
- Wed 09 Dec | Demerara Waves Online News- Guyana | Guyana denies Exxon Mobil’s bid to bury carbon before exploration
  https://demerarawaves.com/2026/12/08/guyana-denies-exxon-mobils-bid-to-bury-carbon-before-exploration/
  > Last Updated on Tuesday, 8 December 2026, 22:02 by . Guyana has refused to grant Exxon Mobil a geological permit to use an offshore shallow water block to bury captured carbon unless exploration first proves that there is no oil and gas, Natural Resources Minister Vickram Bharrat said Tuesday.
## AVGO  (8 leads)
- Wed 09 Dec | Benzinga | Broadcom Earnings Are a Coin Flip on Polymarket - Broadcom (NASDAQ:AVGO)
  https://www.benzinga.com/markets/earnings/26/12/63982723/broadcom-earnings-polymarket-odds-beat-ai-stock-slump-chip-giant
  (page: did not load (403))
- Wed 09 Dec | marketscreener.com | DAX-FLASH: DAX set for solid start, Fed and Broadcom in focus
  https://www.marketscreener.com/news/dax-flash-dax-set-for-solid-start-fed-and-broadcom-in-focus-ce7850dade8df22d
  (page: did not load (403))
- Wed 09 Dec | Gotrade | Fed Decision, Broadcom and Adobe Earnings Tonight
  https://news.google.com/rss/articles/CBMijAFBVV95cUxNd0tadmpsWlhCSW11V21qSmp0N1ZIYkZiRHRaaUU2cjV0Z2ZEeEFwQkdlZ0FEVlNDMktGU0lXWWZweEJEaVN6MF9YZmcyRUJSck50OUJZNDJIRm03bklyOHRLQWd0Y0lyUGZCSG9sMGYzQmRlVWRFWDBqNDlPMG1NbGpILVJFcGVLVzd
  > The Fed decides on rates while Broadcom and Adobe report fourth-quarter results. Wall Street rose on Tuesday, with the S&P 500 up 0.48% to 7,257.08, the Nasdaq Composite up 0.84% and the Dow up 0.63%, according to CNBC data. Today the Fed announces its rate decision at 2 p.m. [Figures on the page: first half; one quarter. Check which one each figure is.]
## BRK.B  (8 leads)
- Wed 09 Dec | WSJ | Buffett’s Investments Traced the Rise and Fall of American Brands
  https://www.wsj.com/finance/investing/buffetts-investments-traced-the-rise-and-fall-of-american-brands-7298713d
  (page: did not load (401))
- Wed 09 Dec | The Globe and Mail | Greg Abel Is Holding On to Warren Buffett's Coca-Cola Stake. New Investors Should Be Patient.
  https://www.theglobeandmail.com/investing/markets/stocks/NVDA-Q/pressreleases/9200002/greg-abel-is-holding-on-to-warren-buffett-s-coca-cola-stake-new-investors-should-be-patient/
  > - The conglomerate collects $848 million a year in dividends on a $1.3 billion cost basis. - Third-quarter results were strong, with unit case volume up 5%. - A free-cash-flow yield near 3.2% is steep for a stock that has underperformed the S&P 500 index over the past 10 years.
- Wed 09 Dec | Haberler.com | He did not leave his $160 billion fortune to his children! Here is Warren Buffett's inheritance plan.
  https://en.haberler.com/he-did-not-leave-his-160-billion-fortune-to-his-2353111/
  > He did not leave his $160 billion fortune to his children! Here is Warren Buffett's inheritance plan. The fate of the nearly $160 billion fortune of investment legend Warren Buffett, who passed away at the age of 96, has been determined.
## WMT  (8 leads)
- Wed 09 Dec | JournalArta | Walmart (WMT): Trading Scenario & Company Context
  https://journalarta.com/en/markets/research/us/2026-12-08-wmt/
  > - Reward : risk - Walmart (WMT) is new on Today’s Idea, in Consumer Staples. The pivot is the next session’s open, near $126.31. - Invalidation at $121.21 is 4.0% below the pivot. Objective 1 at $133.96 is 6.1% above it, a 1.5 : 1 reward-to-risk reference. - Risk is rated 2/5 (Low).
- Wed 09 Dec | scanx.trade | Walmart short interest rises 14.40% to 83.36 million shares
  https://scanx.trade/stock-market-news/equity-markets/walmart-short-interest-rises-14-40-83-36-million-shares/58295144
  > Walmart short interest rises 14.40% to 83.36 million shares - Short interest rose 14.40% to 83.36 million shares as of Nov. - Short interest represents 1.89% of float, below the 4.91% peer average - Days to cover decreased to 3.50 from 3.75 in the prior period
- Tue 08 Dec | Investing.com South Africa | SentinelOne names ex-Boeing and Walmart executive to board By Investing.com
  https://za.investing.com/news/stock-market-news/sentinelone-names-exboeing-and-walmart-executive-to-board-93CH-4617928
  (page: did not load (403))
## V  (8 leads)
- Wed 09 Dec | CoinCodex | Convert 1,000 USDT to Von — Tether to Visa Tokenized Stock - Ondo Converter
  https://coincodex.com/convert/tether/visa-tokenized-stock-ondo/?amount=1000
  > USDT to Von Chart — Historical price of Tether expressed in Von The current USDT to Von exchange rate is 0.002991 USDT and has increased 3.67% over the past 30 days. The USDT to Von price chart indicates the historical change of USDT in Von over the past 30 days.
- Tue 08 Dec | Yahoo Finance | Visa CEO: U.S. Payment Volume Up 10% as Consumer Spending Holds Firm
  https://finance.yahoo.com/markets/stocks/articles/visa-ceo-u-payment-volume-231210347.html
  > - Interested in Visa Inc.? Here are five stocks we like better. payment volume rose about 10% year over year on a roughly $7.5 trillion base, with growth broad-based across spending categories, income bands, and credit and debit; holiday retail spending and cross-border activity also remained resilient.
- Tue 08 Dec | Investing.com | Fintech stock picks: Intuit, Visa and Mastercard compared on fundamentals
  https://www.investing.com/news/stock-market-news/fintech-stock-picks-intuit-visa-and-mastercard-compared-on-fundamentals-93CH-5074491
  (page: did not load (403))
## ORCL  (8 leads)
- Wed 09 Dec | FinanceFeeds | Oracle Stock $97.18: Five Days to Q2 Results, Fed Today
  https://financefeeds.com/oracle-orcl-stock-97-wednesday-fed-decision-five-days-before-q2-results-bull-108-bear-88/
  > - Latest close: $97.18 on Tuesday 8 December, up $2.38 or 2.51 percent from Monday’s $94.80; range $93.93-$97.98 on about 32.8 million shares (StockAnalysis). - After hours: $96.30 at 7:59 p.m. ET on Tuesday, down 0.91 percent from the close (StockAnalysis).
- Wed 09 Dec | marketscreener.com | Oracle Corporation : Buy rating from Jefferies
  https://www.marketscreener.com/news/oracle-corporation-buy-rating-from-jefferies-ce7850dade8cf526
  (page: did not load (403))
- Wed 09 Dec | GuruFocus | Oracle (ORCL) Stock Slides as AI Spending and Cash Flow Worries Mount
  https://www.gurufocus.com/news/9246338/oracle-orcl-stock-slides-as-ai-spending-and-cash-flow-worries-mount
  (page: did not load (403))
- Wed 09 Dec | Yahoo Finance | Does Debt Funded AI Buildout Change The Bull Case For Oracle Stock (ORCL)?
  https://finance.yahoo.com/markets/stocks/articles/does-debt-funded-ai-buildout-001635173.html
  > - Oracle expanded its role in healthcare and media infrastructure as Baylor College of Medicine adopted Oracle Health Data Intelligence and Brand Engagement Network's MYDAS platform became available on Oracle Cloud Marketplace, both running on Oracle Cloud Infrastructure and tapping prebuilt AI tools for research and advertising operations.
- Tue 08 Dec | MarketBeat | Oracle (NYSE:ORCL) Shares Climb 2.5% - Here's Why
  https://www.marketbeat.com/instant-alerts/price-oracle-nyse-orcl-shares-climb-25-heres-why-2026-12-08/
- Tue 08 Dec | Stock Titan | Oracle (ORCL) chief accounting officer Smith had 5,767 shares withheld for taxes at vesting, at $97.52 per share.
  https://www.stocktitan.net/sec-filings/ORCL/form-4-oracle-corp-insider-trading-activity-3ffe2622609c.html
- Tue 08 Dec | MarketWatch | Oracle Corp. stock underperforms Tuesday when compared to competitors despite daily gains
  https://www.marketwatch.com/data-news/oracle-corp-stock-underperforms-tuesday-when-compared-to-competitors-despite-daily-gains-15e9f99e-cc60c0c6cfb3?mod=goog_fin_scmw
- Tue 08 Dec | NewsBreak: Local News & Alerts | Oracle Stock Looks Too Cheap to Ignore Ahead of Its Q2 Earnings
  https://www.newsbreak.com/marketbeat-318743589/5056425741547-oracle-stock-looks-too-cheap-to-ignore-ahead-of-its-q2-earnings
## COST  (8 leads)
- Wed 09 Dec | Nacionale | When is Costco's earnings report? Thursday, December 10, with the call at 2 p.m. PT
  https://www.nacionale.com/en/articles/when-is-costco-earnings-report-q1-fiscal-2027-december-10-call-time
  (page: did not load (403))
- Wed 09 Dec | JournalArta | Costco (COST): Trading Scenario & Company Context
  https://journalarta.com/en/markets/research/us/2026-12-08-cost/
  > - Reward : risk - Costco (COST) is new on Today’s Idea, in Consumer Staples. The pivot is the next session’s open, near $1,086. - Invalidation at $1,053 is 3.0% below the pivot. Objective 1 at $1,135 is 4.5% above it, a 1.5 : 1 reward-to-risk reference. - Risk is rated 2/5 (Low).
- Tue 08 Dec | Stock Titan | A special cash dividend at Costco (COST) triggered a required 236-stock-unit adjustment for EVP Javier Polit.
  https://www.stocktitan.net/sec-filings/COST/form-4-costco-wholesale-corp-new-insider-trading-activity-f61ead7a002c.html
  > Costco’s Polit gets 236 stock units tied to dividend Sentiment and the balance of points Rhea-AI Sentiment reads the wording of the document, how positive or negative its language is on a 1 to 5 scale.
## NFLX  (8 leads)
- Wed 09 Dec | Zacks Investment Research | Zacks Industry Outlook Highlights Netflix, Fox, Sirius and Gray Media
  https://www.zacks.com/stock/news/3041966/zacks-industry-outlook-highlights-netflix-fox-sirius-and-gray-media?cid=CS-YAHOO-FT-press_releases-3041966
  > We use cookies to understand how you use our site and to improve your experience. This includes personalizing content and advertising. Companies such as Netflix, Fox, Sirius XM and Gray Media Inc. 4 Broadcast Radio and Television Industry Trends to Watch
- Wed 09 Dec | ad-hoc-news.de | Netflix stock rises 0.87% to EUR 54.68 before Xetra
  https://www.ad-hoc-news.de/boerse/news/vorboerse/netflix-stock-rises-0-87-prozent-to-eur-54-68-before-xetra/70659257
  > Netflix operates a global streaming entertainment business spanning films, series, games and live programming. On Xetra, the stock closed at EUR 54.21 on Tuesday, December 8, 2026. Netflix business at a glance - Netflix operates a global streaming entertainment business across films, series, games and live programming.
- Wed 09 Dec | TIKR.com | Musk Says AI Will Be “Very Good at Succeeding in the Attention Economy.” So Where Does That Leave Netflix and Meta?
  https://www.tikr.com/blog/musk-says-ai-will-be-very-good-at-succeeding-in-the-attention-economy-so-where-does-that-leave-netflix-and-meta?ref=yahoofinance&tlnk=yf-261208-mmv7xp46
  > - Elon Musk said AI superintelligence will be “very good at succeeding in the attention economy,” as SpaceX’s Grok Imagine passed Alphabet’s Veo 3.1 on an AI video leaderboard. - Meta is better placed than Netflix, since its feeds show whatever holds attention. [Figures on the page: first half; one quarter. Check which one each figure is.]
## INTC  (8 leads)
- Wed 09 Dec | Yahoo Finance | INTC Stock Slides Overnight: Intel Sees Nvidia Taking AI Server CPU Share — But Bets AI Agents Could Double Its Opportunity
  https://finance.yahoo.com/markets/stocks/articles/intc-stock-slides-overnight-intel-042108643.html
  > - Intel expects its AI host chip share to decline as rivals such as Nvidia build their own processors. - Intel and Nvidia are developing a custom Xeon that could help Intel defend its host chip business.
- Wed 09 Dec | Pluang | Intel investors may seek lead-plaintiff status ...
  https://pluang.com/en/news-feed/investor-intel-hadapi-batas-waktu-gugatan-kelompok-sekuritas
  (page: did not load (403))
- Wed 09 Dec | Gotrade | Intel Stock (INTC) Falls 0.5% for 3rd Straight Session (Dec 8)
  https://www.heygotrade.com/en/news/intel-intc-stock-news-december-9-2026/
  > AI-powered contentSome parts of this article are powered by AI. - Intel (INTC) closed at $55.35 on December 8, 2026, a -0.52% move and its third straight losing session. - No report reviewed tied the dip to Intel-specific news; the stock lagged QQQ (Nasdaq-100 ETF), which closed +0.86%, as AMD and Micron also fell.
## LLY  (8 leads)
- Wed 09 Dec | Simply Wall St | Eli Lilly (LLY) Acquires Huntington’s Disease Drug Developer To Widen Neurology Pipeline
  https://simplywall.st/stocks/us/pharmaceuticals-biotech/nyse-lly/eli-lilly/news/eli-lilly-lly-acquires-huntingtons-disease-drug-developer-to
  > - Eli Lilly (NYSE: LLY) agreed to acquire LoQus23, a privately held biotech focused on Huntington’s disease small molecule therapies. - The deal centers on LoQus23’s program that targets the DNA mismatch repair protein MSH3 instead of directly modifying huntingtin protein.
- Wed 09 Dec | Crypto Briefing | Huang's return to Nvidia could quietly benefit Eli Lilly, Bristol Myers Squibb and Thermo Fisher, Motley Fool argues
  https://cryptobriefing.com/huang-return-nvidia-lilly-bristol-thermo/
  > Three life sciences companies with deep Nvidia AI ties may be under-the-radar winners of Jensen Huang's reinstatement, though none has tied any gains to it. Jensen Huang is back running Nvidia, and the market has mostly watched the chipmaker itself.
- Tue 08 Dec | Times West Virginian | Eli Lilly leverages $100B GLP-1 windfall for pursuit of new breakthroughs
  https://www.timeswv.com/news/business/eli-lilly-leverages-100b-glp-1-windfall-for-pursuit-of-new-breakthroughs/article_6d20b5c8-190e-46e5-8973-513a33aeb555.html
  (page: only 50 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
Read 83 lead pages for you (logged in the research log); open a page only where the excerpt is not enough.
- No leads: ALCN, EFIH.
