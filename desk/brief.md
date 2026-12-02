# Desk brief, Wednesday, December 2, 2026

Built by run_data.py. Work for the run, not for publication.

## Steps
- **intraday**: ok in 26s (GitHub Actions). GLOBAL week and month: hourly from TradingView, brent, gold_usd, dxy, btc
- **rates**: ok in 0s (GitHub Actions). Rates: VIX to 2026-12-01 (19.26).
- **valuation**: ok in 22s (GitHub Actions). LLY: $1.30tn, P/E (last 12 months) 43.1, Forecast P/E (fiscal 2026) 38.6 (the four quarters to Sep 2026)
- **movers**: ok in 19s (GitHub Actions). Market values: 39 of 39 updated
- **calendar**: ok in 0s (GitHub Actions). 2027-02-10 LLY results  2026-12-31
- **indicators**: ok in 0s (GitHub Actions). indicators: 49 series; EGX30 mixed, RSI 53.1
- **fairvalue**: ok in 1s (GitHub Actions). fair value: 53 stocks, k 16.7%, median P/E 9.7; cheapest AMOC +98%, MASR +70%, ORWE +70%; dearest ARAB -67%, MOIN -68%, BTFH -70%
- **views**: ok in 0s (GitHub Actions). Views: nothing to change.
- **results**: ok in 53s (GitHub Actions). 
- **news**: ok in 139s (GitHub Actions). 
- **leads**: ok in 88s (GitHub Actions). 
- **sources**: english.mubasher.info: 54 failed, 0 needed a retry (fetch_intraday.py, fetch_valuation.py, fetch_movers.py); query2.finance.yahoo.com: 2 failed, 0 needed a retry (fetch_intraday.py); home.treasury.gov: 1 failed, 0 needed a retry (fetch_rates.py); data.sec.gov: 7 failed, 0 needed a retry (results_due.py); news.google.com: 0 failed, 6 needed a retry.

## What moved (latest close against the one before)
- EGX30 51,439.50 (+0.56%); EGX70 EWI 17,767.10 (+0.27%); USD/EGP 54.08 (-0.76%); Gold 21K 5,740.00 (-1.20%); Brent 94.79 (+4.81%); S&P 500 7,404.20 (+0.81%); Nasdaq 24,800.05 (+1.31%); Bitcoin 59,774.00 (+0.37%)
- Desk stocks that moved 3% or more (each needs its leads opened and a stock line in the research log): INTC +5.6%, AVGO +5.4%, EMFD +3.2%.
- Trend and momentum worth a mention (description only, never a reason on its own):
    - PHDC: In a downtrend: below its 50-day average, which is below the 200-day; RSI 46, neither stretched nor washed out; the 50-day average crossed below the 200-day 3 sessions ago; momentum turned up today (MACD crossed its signal line).
    - AAPL: In an uptrend: above its 50-day average, which is above the 200-day; RSI 52, neither stretched nor washed out; momentum turned down today (MACD crossed its signal line).
    - AVGO: No clear trend: 0.9% above its 50-day average and 6.9% below the 200-day; RSI 54, neither stretched nor washed out; momentum turned up today (MACD crossed its signal line).
    - WMT: In an uptrend: above its 50-day average, which is above the 200-day; RSI 54, neither stretched nor washed out; the 50-day average crossed above the 200-day today; momentum turned down 1 sessions ago (MACD crossed its signal line).

## Movers that still need a reason (top five each way, 5% or more)
- EGX WATP (Modern Co. for Water Proofing) +645.3%; EGX SDTI (Sharm Dreams Co. for Tourism Investment) +13.1%; EGX SCTS (Sues Canal Co. for Technology Settling) +11.9%; EGX KABO (El Nasr Clothing & Textiles) +10.2%; EGX ALUM (Arab Aluminum Co) +7.5%; EGX CRST (Creast mark For Contracting) -11.5%; EGX HBCO (Heibco for Commercial Investments & Real Estate Development) -10.0%; EGX MEPA (Medical Packaging Company) -5.7%; US BE (Bloom Energy) +18.1%; US CBRS (Cerebras Systems) +17.3%; US SMMT (Summit Therapeutics) +15.0%; US MTZ (MasTec) +14.0%; US PS (Pershing Square) +12.5%; US RBRK (Rubrik) -13.6%; US BIP (Brookfield Infrastructure Partners) -6.1%; US CAH (Cardinal Health) -5.5%; US CPRT (Copart) -5.4%; US UHS (Universal Health Services) -5.3%

Leads for them (open before using; never guess a reason):
```
EGX: Mubasher's list failed (HTTP Error 401: Unauthorized); reading the session from TradingView
EGX: 2026-12-01 (TradingView's closes; Mubasher's list refused), 203 stocks
EGX week and month: EGX stocks trading at least EGP 1m a day on average (201)
US: 2026-12-01, 844 companies
US week and month: US companies worth $10bn or more (844)
EGX30 heatmap: 2026-12-01, 31 members
US heatmap: 2026-12-01, 100 members
Market values: 39 of 39 updated

# EGX 2026-12-01
## WATP +645.3%  Modern Co. for Water Proofing
- no headlines found
## SDTI +13.1%  Sharm Dreams Co. for Tourism Investment
- no headlines found
## SCTS +11.9%  Sues Canal Co. for Technology Settling
- no headlines found
## KABO +10.2%  El Nasr Clothing & Textiles
- no headlines found
## ALUM +7.5%  Arab Aluminum Co
- Sun 29 Nov | ad-hoc-news.de | Arab Aluminum stock: Nine-Month Profit Reaches EGP 11.42 Million
  https://www.ad-hoc-news.de/boerse/news/nebenwerte/arab-aluminum-stock-nine-month-profit-reaches-egp-11-42-million/70567708
  > Arab Aluminum returned to profitability in the first nine months of 2026, with net income reaching EGP 11.42 million after a net loss of EGP 6.60 million in the comparable period. [Figures on the page: unaudited or preliminary; nine months. Check which one each figure is.]
## CRST -11.5%  Creast mark For Contracting
- Mon 30 Nov | آراب فاينانس | Creast Mark for Contracting swings to profits in Q1 2025
  https://arabfinance.com/en/news/25545
  (page: only 13 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## HBCO -10.0%  Heibco for Commercial Investments & Real Estate Development
- no headlines found
## MEPA -5.7%  Medical Packaging Company
- no headlines found
## UBEE -4.2%  United Bank
- Tue 01 Dec | Investify | UBL Company Profile - United Bank Ltd
  https://www.investify.pk/company/UBL/profile
- Mon 30 Nov | Investify | UBL Stock Discussion and Investor Sentiment - United Bank Ltd
  https://www.investify.pk/company/UBL/discussion
- Mon 30 Nov | Investify | UBL Financial Results & Fundamentals - United Bank Ltd
  https://www.investify.pk/company/UBL/fundamentals
## AIDC -4.2%  Arabia for Investment and Development
- no headlines found

# US 2026-12-01
## BE +18.1%  Bloom Energy
- Wed 02 Dec | Investing.com Australia | Jefferies cuts Bloom Energy stock price target to $227 on demand uncertainty
  https://au.investing.com/news/stock-market-news/jefferies-cuts-bloom-energy-stock-price-target-to-227-on-demand-uncertainty-93CH-4804784
  (page: did not load (403))
- Wed 02 Dec | Yahoo Finance | Bloom Energy (BE) Is Suddenly Taking Wall Street by Storm. Here’s What’s Happening
  https://finance.yahoo.com/markets/stocks/articles/bloom-energy-suddenly-taking-wall-022032410.html
  > (NYSE:BE) is one of the 10 Stocks Making Double-Digit Gains Look Easy. Bloom Energy soared by 18.09 percent on Tuesday to close at $227.22 apiece after being tapped to supply its largest contract so far to Space Exploration Technologies Corp.
- Wed 02 Dec | TradingView | BE Stock Hits Over 1-Month High On SpaceX Deal Buzz — Ross Gerber Calls Bloom ‘Critical To The AI Buildout’
  https://www.tradingview.com/news/stocktwits:228210826094b:0-be-stock-hits-over-1-month-high-on-spacex-deal-buzz-ross-gerber-calls-bloom-critical-to-the-ai-buildout/
  > BE Stock Hits Over 1-Month High On SpaceX Deal Buzz — Ross Gerber Calls Bloom ‘Critical To The AI Buildout’ - Gerber Kawasaki CEO Ross Gerber noted Bloom’s potential deal with SpaceX in a post on X, saying “Bloom energy solutions have become critical to the AI buildout.”
- Tue 01 Dec | Barron's | Nvidia, Cerebras, Bloom Energy, Anthropic, Marvell, and More Stocks That Explain Today’s Market
  https://www.barrons.com/articles/stock-movers-e0a41580
  (page: did not load (401))
## CBRS +17.3%  Cerebras Systems
- Wed 02 Dec | www.trendingtopics.eu | Cerebras Stock Jumps 17% After Nvidia Deal
  https://www.trendingtopics.eu/cerebras-stock-nvidia-deal-17-percent/
  > If you can’t beat Nvidia, join Nvidia, and Wall Street applauds. Shares of Cerebras Systems closed at $116.77 (around €105) on Nasdaq on Tuesday, up 17.3 percent. During the day, they climbed as high as $128.17, almost 29 percent above Monday’s close.
- Wed 02 Dec | ИФЗ РАН | Why Cerebras Stock Soared 17% On Its Nvidia Partnership And What Comes Next
  https://geosirius.ifz.ru/cerebras-stock-soared-17-nvidia-partnership-comes-next
  > Cerebras stock jumped 17% on December 1, 2026, after the wafer-scale chipmaker and Nvidia announced a multiyear collaboration to speed up AI agent inference. For years, people framed this matchup as a David-versus-Goliath cage fight.
- Wed 02 Dec | Investing.com Australia | Needham reiterates Cerebras Systems stock Buy on Nvidia collaboration By Investing.com
  https://au.investing.com/news/stock-market-news/needham-reiterates-cerebras-systems-stock-buy-on-nvidia-collaboration-93CH-4805309
  (page: did not load (403))
- Wed 02 Dec | Yahoo Finance | Cerebras Systems (CBRS) Stock Is Breaking Records. What’s Driving the Rally?
  https://finance.yahoo.com/markets/stocks/articles/cerebras-systems-cbrs-stock-breaking-021815639.html
  > (NASDAQ:CBRS) is one of the 10 Stocks Making Double-Digit Gains Look Easy. Cerebras Systems rallied to a new 52-week high on Tuesday following news that it joined forces with AI bellwether Nvidia Corp.
## SMMT +15.0%  Summit Therapeutics
- Wed 02 Dec | NewsBreak: Local News & Alerts | Summit Therapeutics Lung Cancer Drug Tops Pembrolizumab in Late-Stage Trial
  https://www.newsbreak.com/marketbeat-318743589/5038977988056-summit-therapeutics-lung-cancer-drug-tops-pembrolizumab-in-late-stage-trial
  > MarketBeat is a financial media company that empowers individual investors to make better trading decisions with real-time financial data, best-in-class research tools, and financial analysis. Summit Therapeutics Lung Cancer Drug Tops Pembrolizumab in Late-Stage Trial - Interested in Summit Therapeutics PLC?
- Wed 02 Dec | Yahoo Finance | Summit Therapeutics (SMMT) Just Soared 15%. Is it Setting Up for a Pivotal Moment?
  https://finance.yahoo.com/markets/stocks/articles/summit-therapeutics-smmt-just-soared-020633559.html
  > (NASDAQ:SMMT) is one of the 10 Stocks Making Double-Digit Gains Look Easy.
- Tue 01 Dec | The Motley Fool | Summit Therapeutics Stock Skyrockets After Its Lung Cancer Drug Outperforms Keytruda
  https://www.fool.com/investing/2026/12/01/summit-therapeutics-stock-skyrockets-after-its-lung-cancer-drug-outperforms-keytruda/
  > By and large, Monday wasn't an exciting trading session for healthcare stocks. The shining exception was Summit Therapeutics (SMMT +15.04%), which saw its share price nearly double over the course of the day.
- Tue 01 Dec | Investing.com Australia | Summit Therapeutics stock target reaffirmed by Stifel on HARMONi-3 PFS win over Keytruda
  https://au.investing.com/news/stock-market-news/summit-therapeutics-stock-target-reaffirmed-by-stifel-on-harmoni3-pfs-win-over-keytruda-93CH-4804563
  (page: did not load (403))
## MTZ +14.0%  MasTec
- Tue 01 Dec | GuruFocus | MasTec Inc (MTZ) Stock Up 14.0% and Still Undervalued -- GF Score: 90/100
  https://www.gurufocus.com/news/9233801/mastec-inc-mtz-stock-up-140-and-still-undervalued-gf-score-90100
  (page: did not load (403))
- Tue 01 Dec | TipRanks | MasTec Announces Pricing of $1.5 Billion Senior Notes Offering
  https://www.tipranks.com/news/company-announcements/mastec-announces-pricing-of-1-5-billion-senior-notes-offering
  (page: did not load (403))
- Tue 01 Dec | Quiver Quantitative | MasTec shares surge as investors appear to refocus on backlog, guidance and balance-sheet moves
  https://www.quiverquant.com/news/MasTec+shares+surge+as+investors+appear+to+refocus+on+backlog,+guidance+and+balance-sheet+moves
  > MasTec (MTZ) is up 13.9% today. Here is some analysis on what might have caused this price movement. Analysis: A single definitive catalyst is not obvious, but the move appears tied to investors revisiting MasTec’s strong operating backdrop while treating recent financing actions as manageable.
- Tue 01 Dec | GuruFocus | MasTec (MTZ) Stock Is Up 8.9% Today: Rises With Quanta and Construction Peers
  https://www.gurufocus.com/news/9233237/mastec-mtz-stock-is-up-89-today-rises-with-quanta-and-construction-peers
  (page: did not load (403))
## PS +12.5%  Pershing Square
- Wed 02 Dec | The Globe and Mail | Analysts Are Neutral on These Financial Stocks: Pershing Square Inc. (PS), Apollo Global Management (APO)
  https://www.theglobeandmail.com/investing/markets/stocks/APO/pressreleases/9091101/analysts-are-neutral-on-these-financial-stocks-pershing-square-inc-ps-apollo-global-management-apo/
  > Analysts Are Neutral on These Financial Stocks: Pershing Square Inc. (PS), Apollo Global Management (APO) Analysts fell to the sidelines weighing in on Pershing Square Inc. RBC Capital analyst Kenneth Lee maintained a Hold rating on Pershing Square Inc. yesterday and set a price target of $45.00.
- Tue 01 Dec | Yahoo! Finance Canada | Pershing Square Holdings, Ltd. (PSH.L) Stock Price, News, Quote & History
  https://ca.finance.yahoo.com/quote/PSH.L/
  (page: did not load (404))
- Tue 01 Dec | Yahoo! Finance Canada | Pershing Square Inc. (PS) Stock Price, News, Quote & History
  https://ca.finance.yahoo.com/quote/PS/
  (page: did not load (404))
- Mon 30 Nov | Yahoo Finance | B57.F Interactive Stock Chart | Pershing Square Inc. R Stock
  https://finance.yahoo.com/chart/B57.F
  (page: did not load (404))
## RBRK -13.6%  Rubrik
- Wed 02 Dec | 24/7 Wall St. | Jim Cramer Says “I Don’t Want to Bet Against Rubrik” After Its Drop
  https://247wallst.com/investing/2026/12/01/jim-cramer-says-i-dont-want-to-bet-against-rubrik-after-its-drop/
  > Jim Cramer Says “I Don’t Want to Bet Against Rubrik” After Its Drop This post may contain links from our sponsors and affiliates, and Flywheel Publishing may receive compensation for actions taken through them.
- Wed 02 Dec | Yahoo Finance | Jim Cramer Says “I Don’t Want to Bet Against Rubrik” After Its Drop
  https://finance.yahoo.com/markets/stocks/articles/jim-cramer-says-don-t-000716981.html
  > - Rubrik (RBRK) sank 15% despite beating every major estimate, and Jim Cramer says he doesn't "want to bet against Rubrik." - Sellers focused on fourth-quarter revenue guidance below the quarter just reported, implying growth of just 21% versus 32% subscription ARR growth.
- Tue 01 Dec | Yahoo Finance | Why Is Rubrik (RBRK) Pushing New Cloud Security Tools Now?
  https://finance.yahoo.com/technology/articles/why-rubrik-rbrk-pushing-cloud-231912919.html
  > - Rubrik (NYSE:RBRK) introduced Configuration Resilience for Microsoft 365, targeting configuration-level protection for enterprise cloud environments. - The company also rolled out expanded security and backup capabilities for Microsoft Azure Cosmos DB to address cloud database risks.
- Tue 01 Dec | Barron's | Rubrik Stock Drops on Earnings but AI Security Needs Will Fuel Growth
  https://www.barrons.com/articles/rubrik-earnings-stock-price-07b08dc8
  (page: did not load (401))
## BIP -6.1%  Brookfield Infrastructure Partners
- Tue 01 Dec | 24/7 Wall St. | BIP Stock Price Prediction 2026-2027 | Brookfield Infrastructure Partners Forecast
  https://247wallst.com/companies/bip/price-prediction?tpid=1698211&tv=link&tc=in_content
  > Brookfield Infrastructure Partners L.P Set by 24/7 Wall St.’s proprietary analysis of professional targets, profit trajectory, sector, risk, and retail attention. |  | $50.39 | $45.84 | BUY | +9.9% | |  | $49.58 | $42.94 | BUY | +15.5% |
- Tue 01 Dec | MarketBeat | Brookfield Infrastructure Partners (NYSE:BIP) Stock Price Down 4.5% - Here's Why
  https://www.marketbeat.com/instant-alerts/price-brookfield-infrastructure-partners-nyse-bip-stock-price-down-45-heres-why-2026-12-01/
  > Brookfield Infrastructure Partners (NYSE:BIP) Stock Price Down 4.5% - Here's Why - Brookfield Infrastructure Partners shares fell 4.5% to about $46.32, while trading volume was 68% below its average. - Analysts maintain a “Moderate Buy” consensus from 10 Buy and two Hold ratings, with an average price target of $46.70.
- Tue 01 Dec | The Globe and Mail | Brookfield Infrastructure Renews Normal Course Issuer Bids
  https://www.theglobeandmail.com/investing/markets/markets-news/Tipranks/9081726/brookfield-infrastructure-renews-normal-course-issuer-bids/
  > Brookfield Infrastructure Renews Normal Course Issuer Bids The latest update is out from Brookfield Infrastructure ( (BIP) ). Brookfield Infrastructure Partners Inc. 19, 2026, after the corporate simplification closed, BIP Inc. 30, 2026, the TSX accepted notices from BIP Inc.
- Tue 01 Dec | Seeking Alpha | Brookfield: BIPC/BIP Simplification And Leveraged Strategy Played Out As Expected
```

## Results to record (results_due.py)
## Out and not yet recorded: write lastResults, and for an Egyptian stock run set_results.py
### CLHO
- Mon 30 Nov | آراب فاينانس | Cleopatra Hospital Company’s consolidated profits down 16% YoY in 2022
  https://www.arabfinance.com/en/news/2412
- lastResults written but set_results.py not run, so the P/E is still on the old quarter: TMGH, PHDC, SWDY, FWRY, HRHO, JUFO, ALCN, MFPC, EAST, EFIH, AMOC, SKPC, EFID.
- Already recorded: WMT, COMI, ABUK, ETEL, ORAS, EMFD, BQDC, EGAL.

## Coming up (seven days)
- 2026-12-02 ALCN results (expected)  <- write its preview
- 2026-12-02 EGAL results (expected)  <- write its preview
- 2026-12-02 NVDA dividend
- 2026-12-07 GOOGL dividend
- 2026-12-09 AVGO results (expected)

## Views
- judged wrong with no lesson yet: Telecom Egypt holds its ground into MSCI's November 30 inclusion  <- write its `lesson`
- judged right with no lesson yet: Gas rationing keeps fertilizer stocks under pressure through November  <- write its `lesson`
    Views: nothing to change.

## Fair value
- Changed since the last run: QNBE +27% -> +28% (low -> medium); ORHD +28% -> +25% (medium -> high); ADIB +23% -> +24% (high -> medium); HDBK -10% -> -5% (low -> medium); ARAB -69% -> -67% (low -> medium).
- Figures to check before trusting (a P/E under 3 or upside above 80%): AMOC (P/E 4.5, +98%).
- In the ten cheapest or dearest with no note: ORWE, EAST, EMFD, MCQE, PHAR, MTIE, MHOT, RAYA, AMIA, BINV, ARAB.

## Due today
- Nothing beyond the daily steps.

## News leads by stock (stock_news.py; all leads for stocks that moved 2% or more, three for the rest)
News leads for the last 2 days, 2026-12-02. Open each story before using it.
## COMI  (8 leads)
- Tue 01 Dec | بوابة المصرف | «التجاري الدولي»: شراكاتنا مع الشركات تتجاوز الحلول المالية لدعم التوسع والنمو
  https://www.almasraf.news/التجاري-الدولي-شراكاتنا-مع-الشركات/
  > أكد البنك التجاري الدولي – مصر (CIB) أن علاقاته مع عملاء قطاع الشركات لا تتوقف عند توفير التمويل والخدمات المصرفية. وإنما تمتد إلى مساندة خطط التوسع وتنمية الأعمال، من خلال حلول مالية تتناسب مع الأهداف الاستراتيجية لكل شركة. التجاري الدولي يعزز الشراكات الاستراتيجية مع الشركات
- Tue 01 Dec | الرئيس نيوز | 10 مليارات جنيه تداولات المصرية للاتصالات والبنك التجاري الدولي يقترب من المركز الثاني
  https://www.alraeesnews.com/349831
  > 10 مليارات جنيه تداولات المصرية للاتصالات والبنك التجاري الدولي يقترب من المركز الثاني
- Tue 01 Dec | بوابة المصرف | «التجاري الدولي» يربط الحلول المصرفية بأولويات الشركات وخططها للنمو
  https://www.almasraf.news/التجاري-الدولي-يربط-الحلول-المصرفي/
  > أكد البنك التجاري الدولي – مصر CIB أن شراكاته مع عملائه من الشركات تتجاوز تقديم الحلول المالية والخدمات المصرفية التقليدية، لتشمل دعم خطط التوسع وتنمية الأعمال، بما يساعد الشركات على تحقيق أهدافها الاستراتيجية وتعزيز مسارات نموها.
## TMGH  (8 leads)
- Wed 02 Dec | CairoScene | TMG Becomes First Company to Receive Egypt’s Tax Excellence Card
  https://cairoscene.com/News/TMG-Becomes-First-Company-to-Receive-Egypt-s-Tax-Excellence-Card
  > TMG Becomes First Company to Receive Egypt’s Tax Excellence Card Talaat Moustafa Group also ranked first in the large taxpayers category for its commitment to voluntary tax compliance.
- Tue 01 Dec | دار المعارف | نتائج البحث عن : عمر هشام طلعت مصطفى
  https://daralmaref.com/ui/front/Search/عمر-هشام-طلعت-مصطفى.aspx?from=keywords
  (page: did not load (403))
- Tue 01 Dec | آراب فاينانس | TMG generates EGP 200B sales from SouthMed in 6 days
  https://www.arabfinance.com/en/news/16359
  (page: only 13 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## ETEL  (8 leads)
- Wed 02 Dec | Business Upturn | Tejas Networks deploys optical transport solution on Telecom Egypt's network
  https://businessupturn.com/business/tejas-networks-deploys-optical-transport-solution-on-telecom-egypts-network/
  > Tejas Networks Limited, a noted provider of optical, broadband, and wireless networking solutions, has announced the successful deployment of its high-capacity optical transport solution on Telecom Egypt's live network. This deployment followed extensive validation of the solution's 400 Gbps transmission performance and reliability against the technical specifications set by Telecom Egypt.
- Wed 02 Dec | Sahi | Tejas Networks Implements 400 Gbps Optical Transport System On Telecom Egypt Network
  https://www.sahi.com/news/tejas-networks-implements-400-gbps-optical-transport-system-on-telecom-egypt-network
  > Tejas Networks Implements 400 Gbps Optical Transport System On Telecom Egypt Network Tejas Networks implemented a high-capacity optical transport system for Telecom Egypt, validated at 400 Gbps performance, advancing international network expansion efforts.
- Wed 02 Dec | Business Upturn | Tejas Networks Telecom Egypt deployment: TJ1600 optical platform live, 400 Gbps validated
  https://businessupturn.com/business/corporates/tejas-networks-400g-optical-transport-solution-goes-live-on-telecom-egypts-network/
  > Tejas Networks has announced the successful deployment of its high capacity optical transport solution on Telecom Egypt's live network. The company said the 400 Gbps transmission performance and reliability were validated against Telecom Egypt's technical specifications. It disclosed the news in a press release filed with the NSE and BSE on 2 December 2026.
## PHDC  (3 leads)
- Mon 30 Nov | PropNewsTime | Palm Hills Developments' Abu Dhabi land agreement expires, firm reviews next steps with Wave Seven
  https://propnewstime.com/latestnewsstories/NDEzOTg=/palm-hills-developments-abu-dhabi-land-agreement-expires-firm-reviews-next-steps-with-wave-seven
  > The Gulf conflict has disrupted global supply chains, pushed... REITs have changed the way commercial real estate is owned a... Egyptian developer Palm Hills Developments has lost the land agreement behind its first project outside Egypt. Its musataha agreement for a 1.87 million square metre plot next to Saadiyat Island in Abu Dhabi has expired.
- Mon 30 Nov | آراب فاينانس | بالم هيلز ترتفع بأرباحها في 6 شهور
  https://arabfinance.com/ar/news/6906
  (page: only 10 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Mon 30 Nov | شبكة تواصل الإخبارية | "بالم هيلز" تتعثر في مشروع أبوظبي.. وياسين منصور يبحث عن أرض بديلة في الإمارات
  https://twaslnews1.twaslnews.com/8545783/
  (page: did not load (403))
## SWDY  (8 leads)
- Tue 01 Dec | CNN الاقتصادية | بورصة مصر.. «السويدي إليكتريك» يتصدر قائمة الـ5 الكبار بارتفاع 2.6% و 250 مليار جنيه قيمة سوقية
  https://cnnbusinessarabic.com/finance-markets/1153766/بورصة-مصر-السويدي-إليكتريك-يتصدر-قائمة-ال5-الكبار-بارتفاع-26-و-250-مليار-جنيه-قيمة-سوقية
  > تباين أداء أكبر خمس شركات من حيث القيمة السوقية ضمن قائمة الأسهم المصرية، خلال تعاملات الثلاثاء، مع ارتفاع أسهم ثلاث شركات مقابل تراجع سهمين، فيما حافظ البنك التجاري الدولي على صدارة الترتيب بقيمة سوقية بلغت 422.24 مليار جنيه.
- Tue 01 Dec | آراب فاينانس | السويدي اليكتريك تكشف تفاصيل تطوير منطقة صناعية في المثلث الذهبي بسفاجا
  https://www.arabfinance.com/ar/news/27356
  (page: only 14 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Tue 01 Dec | آراب فاينانس | EgyptERA licenses Elsewedy Plug, Ikarus Electric to set up EV recharging stations
  https://www.arabfinance.com/en/news/5311
  (page: only 15 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Tue 01 Dec | آراب فاينانس | UAE’s Electra Investment acquires 20% stake in Elsewedy Electric
  https://www.arabfinance.com/en/news/16341
  (page: only 12 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Tue 01 Dec | تليجراف مصر | السويدي إليكتريك: إنتاج 25 ألف شاحن سيارات كهربائية سنويا
  https://www.egypttelegraph.com/article/301882/السويدي-إليكتريك-إنتاج-25-ألف-شاحن-سيارات
- Mon 30 Nov | EnterpriseAM | Elsewedy’s Qatari JV takes QAR 500 mn order to build Kahramaa’s 400 kV Semaisma-8
  https://enterpriseam.com/egypt/2026/12/01/elsewedys-qatari-jv-takes-qar-500-mn-order-to-build-kahramaas-400-kv-semaisma-8/
- Mon 30 Nov | جريدة أخبار اليوم الجزائرية | كورتل يستقبل وفدا عن السويدي إليكتريك
  https://www.akhbarelyoum.dz/ar/200243/200300/347940-0
- Mon 30 Nov | التعمير | تحالف «السويدي إليكتريك» يتعاقد على تنفيذ محطة «سميسمة-8» في قطر بقيمة 500 مليون ريال
  https://eltaameer.com/archives/487821
## ORAS  (8 leads)
- Mon 30 Nov | آراب فاينانس | Orascom Construction’s consolidated profit sinks 84.74% YoY in H1
  https://arabfinance.com/en/news/17847
  (page: only 12 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Mon 30 Nov | شبكة تواصل الإخبارية | أوراسكوم كونستراكشون تعلن بدء تداول الأسهم الجديدة ببورصتي أبوظبي ومصر
  https://twaslnews1.twaslnews.com/8543670/
  (page: did not load (403))
- Mon 30 Nov | Masrawy | أوراسكوم كونستراكشون تعلن إدراج وبدء تداول الأسهم الجديدة في بورصتي أبوظبي ومصر
  https://www.masrawy.com/news/news_economy/details/2026/11/30/3086881/أوراسكوم-كونستراكشون-تعلن-إدراج-وبدء-تداول-الأسهم-الجديدة-في-بورصتي-أبوظبي-ومصر?amp
  > أوراسكوم كونستراكشون تعلن إدراج وبدء تداول الأسهم الجديدة في بورصتي أبوظبي ومصر أعلنت شركة أوراسكوم كونستراكشون إتمام إدراج وبدء تداول 97.2 مليون سهم جديد في كل من سوق أبوظبي للأوراق المالية والبورصة المصرية، وذلك ضمن إجراءات الاندماج مع شركة "أو سي آي إن في" (OCI)، وفقًا لبيان مرسل إلي البورصة المصرية.
## FWRY  (4 leads)
- Tue 01 Dec | التعمير | محمد فريد: 8 قطاعات جاهزة للترويج الفوري وجذب الاستثمارات دون تعديلات تنظيمية
  https://eltaameer.com/archives/487928
  > محمد فريد: إطلاق منصة زيادات رؤوس الأموال خلال أسابيع.. وتراجع متوسط تأسيس الشركات إلكترونيًا إلى يومين بدلًا من 31 يومًا و20% فقط من الواردات منتجات تامة الصنع
- Tue 01 Dec | اليوم السابع | كبار الملاك يبيعون أسهم في كوبر وأطلس والشرقية.. وشراء بشركات القلعة وفوري
  https://www.youm7.com/story/2026/12/1/كبار-الملاك-يبيعون-أسهم-في-كوبر-وأطلس-والشرقية-وشراء-بشركات/7638776
  > شهدت تعاملات الداخليين والمساهمين الرئيسيين والمجموعات المرتبطة بهم بالبورصة المصرية خلال جلسة تداول أمس الإثنين، تنفيذ عدد من عمليات البيع والشراء على أسهم 19 شركة، تنوعت بين تعاملات أعضاء داخليين ومجموعات مرتبطة بأعضاء داخليين ومساهمين رئيسيين، إلى جانب عمليات ضمن نظام الإثابة والتحفيز.
- Mon 30 Nov | آراب فاينانس | اتفاقية بين سفريكو العقارية وفوري لمنح الثانية حصة 80% في مبنى سفريكو الإداري
  https://arabfinance.com/ar/news/18144
  (page: only 16 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Mon 30 Nov | https://www.youlyou.com/ | القلعة وفوري يتصدران مشتريات كبار المساهمين بالبورصة بإجمالي 2.1 مليون سهم
  https://www.youlyou.com/106076
  > 1- القلعة للاستثمارات المالية تسجل شراء مليوني سهم عبر مجموعة مرتبطة بأحد الداخليين 2- فوري لتكنولوجيا البنوك والمدفوعات الإلكترونية تسجل شراء 100 ألف سهم عبر مجموعة مرتبطة بأحد الداخليين 3- إجمالي مشتريات المجموعات المرتبطة بالداخليين في الشركتين يبلغ 2.1 مليون سهم 4- كوبر للاستثمار التجاري والتطوير العقاري تتصدر عمليات البيع بكمية 10 ملايين سهم
## ABUK  (7 leads)
- Wed 02 Dec | جريدة الدستور | كأس عاصمة مصر..زد يواجه وادي دجلة والسويس بتروجت يستضيف أبوقير للأسمدة
  https://www.dostor.org/5798346
  (page: did not load (403))
- Wed 02 Dec | ad-hoc-news.de | Abu Qir Fertilizers stock: Egypt weighs MOPCO combination
  https://www.ad-hoc-news.de/boerse/news/nebenwerte/abu-qir-fertilizers-stock-egypt-weighs-mopco-combination/70574178
  > Egypt is studying a possible combination of Abu Qir Fertilizers and MOPCO, bringing the two listed nitrogen fertilizer producers into one group. Hashem El-Sayed, an assistant to the prime minister who heads the government unit for state-owned companies, discussed the potential acquisition on December 1, according to DNE Africa.
- Tue 01 Dec | آراب فاينانس | أبوقير للأسمدة تدرس الاستثمار في مشروع إعادة تأهيل مصانع شركة الدلتا للأسمدة
  https://www.arabfinance.com/ar/news/18758
  (page: only 15 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Tue 01 Dec | DNE Africa | Abu Qir Fertilizers and MOPCO: Egypt eyes 2-firm deal
  https://africa.dailynewsegypt.com/egypt-abu-qir-fertilizers-mopco-merger/
  > Egypt’s government is studying a deal to combine Abu Qir Fertilizers and MOPCO, the country’s two largest listed nitrogen fertiliser makers, in a single company, Hashem El-Sayed, an assistant to the prime minister, said in Cairo on Tuesday.
- Tue 01 Dec | الشرق بلومبرغ | مصر تدرس جمع "موبكو" و"أبو قير للأسمدة" في كيان "ضخم"
  https://asharqbusiness.com/companies/158681/مصر-تدرس-جمع-موبكو-و-أبو-قير-للأسمدة-في-كيان-واحد-ضخم/
- Tue 01 Dec | جريدة البورصة | الحكومة تدرس استحواذ «موبكو» على «أبوقير للأسمدة» أو العكس لخلق كيان أكبر
  https://alborsaanews.com/2026/12/01/2010652
- Mon 30 Nov | آراب فاينانس | Abu Qir Fertilizers resumes operations after receiving feed-in gases
  https://arabfinance.com/en/news/16055
## HRHO  (8 leads)
- Tue 01 Dec | اخبارك نت | «إي إف جي هيرميس»: الطلب المتزايد على خدمات التكنولوجيا المالية يفتح آفاقًا جديدة للنمو | أموال الغد
  https://akhbarak.net/news/details/49582308/4/إي-إف-جي-هيرميس-الطلب-المتزايد-على-خدمات-التكنولوجيا-المالية-يفتح-آفاق-ا-جديدة-للنمو-أموال-الغد
  > قال مصطفى جاد، رئيس قطاع الترويج وتغطية الاكتتابات في إي إف جي هيرميس، إن قطاع التكنولوجيا المالية في الأسواق الناشئة، ومنها مصر والشرق الأوسط والهند وأمريكا اللاتينية، يمتلك فرص نمو واسعة، في ظل التوجه نحو دمج أكبر عدد ممكن من المواطنين داخل المنظومة المالية الرسمية، وتسهيل حصولهم على الخدمات المصرفية والتمويلية ووسائل الدفع المختلفة.
- Tue 01 Dec | جريدة المال | بقيمة تداولات 255.7 مليار جنيه.. إي إف جي هيرميس تتصدر شركات الوساطة في تعاملات المؤسسات خلال 11 شهرًا
  https://almalnews.com/2150776/بقيمة-تداولات-255-7-مليار-جنيه-إي/
  > تصدرت شركة «إي إف جي هيرميس الدولية للسمسرة في الأوراق المالية» قائمة شركات الوساطة المالية من حيث قيمة تداول المؤسسات (السوق الرئيسية - سوق الشركات الصغيرة والمتوسطة - خارج المقصورة، شاملة السندات والصفقات)، خلال أول 11 شهرًا من العام الجاري، إذ استحوذت على حصة سوقية بلغت 18.2% من إجمالي التعاملات، مسجلة قيمة تداول بلغت 255.79 ...
- Mon 30 Nov | بوابة التكنولوجيا المالية | «هيرميس» تتوقع ارتفاع سهم «حالاً» بنسبة 66% إلى 34.7 جنيه
  https://fintechgate.net/258894
  > 48.1 مليار جنيه محفظة التمويلات «هيرميس» تتوقع ارتفاع سهم «حالاً» بنسبة 66% إلى 34.7 جنيه توقع قطاع البحوث في إي إف جي هيرميس (EFG Hermes Research) ارتفاع سعر سهم شركة إم إن تي – حالاً، المدرجة بالبورصة المصرية، بنسبة 66% ليبلغ 34.7 جنيه للسهم، مقابل سعر إغلاق مرجعي يبلغ نحو 20.9 جنيه.
## CLHO  (1 leads)
- Mon 30 Nov | آراب فاينانس | Cleopatra Hospital Company’s consolidated profits down 16% YoY in 2022
  https://www.arabfinance.com/en/news/2412
  (page: only 13 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## JUFO  (8 leads)
- Tue 01 Dec | أهل مصر | أسعار ألبان جهينة
  https://ahlmasrnews.com/tags/1465224/أسعار-ألبان-جهينة
  (page: only 14 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Tue 01 Dec | جريدة المال | جهينة ترفع أسعار الألبان اليوم .. سعر عبوة اللبن 1 لتر تصل لـ57 جنيهًا للمستهلك
  https://almalnews.com/2150929/جهينة-ترفع-أسعار-الألبان-اليوم-سعر-عبوة/
  > أخطرت شركة جهينة للتجار والموزعين بتطبيق زيادات جديدة على أسعار عدد من منتجات الألبان، اعتبارًا من اليوم الثلاثاء، وفقًا لقائمة الأسعار الجديدة التي أرسلتها الشركة إلى المتعاملين معها، وشملت الزيادات مجموعة من أصناف اللبن بأحجام وعبوات مختلفة.
- Tue 01 Dec | شبكة تواصل الإخبارية | جهينة ترفع أسعار عدد من منتجات الألبان.. و57 جنيهًا سعر عبوة اللبن لتر
  https://twaslnews1.twaslnews.com/8614406/
  (page: did not load (403))
## ALCN  (3 leads)
- Tue 01 Dec | آراب فاينانس | Alexandria Container’s profits up 23% YoY in H1 FY2023/24
  https://www.arabfinance.com/en/news/11344
  (page: only 12 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Tue 01 Dec | آراب فاينانس | Alexandria Container’s profits grow 88% YoY in Q1 FY2024/25
  https://www.arabfinance.com/en/news/19870
  (page: only 12 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Tue 01 Dec | آراب فاينانس | Alexandria Container’s board nod to capital increase
  https://www.arabfinance.com/en/news/14313
  (page: only 10 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## MFPC  (8 leads)
- Wed 02 Dec | ad-hoc-news.de | Abu Qir Fertilizers stock: Egypt weighs MOPCO combination
  https://www.ad-hoc-news.de/boerse/news/nebenwerte/abu-qir-fertilizers-stock-egypt-weighs-mopco-combination/70574178
  > Egypt is studying a possible combination of Abu Qir Fertilizers and MOPCO, bringing the two listed nitrogen fertilizer producers into one group. Hashem El-Sayed, an assistant to the prime minister who heads the government unit for state-owned companies, discussed the potential acquisition on December 1, according to DNE Africa.
- Tue 01 Dec | DNE Africa | Abu Qir Fertilizers and MOPCO: Egypt eyes 2-firm deal
  https://africa.dailynewsegypt.com/egypt-abu-qir-fertilizers-mopco-merger/
  > Egypt’s government is studying a deal to combine Abu Qir Fertilizers and MOPCO, the country’s two largest listed nitrogen fertiliser makers, in a single company, Hashem El-Sayed, an assistant to the prime minister, said in Cairo on Tuesday.
- Tue 01 Dec | فيتو | أخبار الاقتصاد اليوم: ارتفاع أسعار الحديد وتراجع سعر الذهب والدولار.. الحكومة تدرس دمج «موبكو» و«أبو قير للأسمدة».. البورصة تربح 18 مليار جنيه
  https://www.vetogate.com/5782537
  > أخبار الاقتصاد اليوم: ارتفاع أسعار الحديد وتراجع سعر الذهب والدولار.. الحكومة تدرس دمج «موبكو» و«أبو قير للأسمدة».. البورصة تربح 18 مليار جنيه شهدت أسعار الذهب تراجعا بنحو 100 جنيه خلال حركة تعاملات مساء اليوم الثلاثاء 1 ديسمبر 2026 داخل أسواق الصاغة، وفقًا لآخر تحديث للأسعار، وسط متابعة مستمرة لتحركات المعدن الأصفر محليًا وعالميًا.
## EAST  (6 leads)
- Mon 30 Nov | آراب فاينانس | تنفيذ صفقة حجم كبير على أسهم إيسترن كومباني بـ 500 مليون جنيه
  https://arabfinance.com/ar/news/19756
  (page: only 15 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Mon 30 Nov | آراب فاينانس | المتحدة للتبغ تتفاوض لشراء حصة أقلية في الشرقية للدخان المصرية
  https://arabfinance.com/ar/news/6834
  (page: only 13 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Mon 30 Nov | جريدة البورصة | صفقات المصرية للاتصالات والشرقية للدخان ترفع تداولات البورصة إلى مستوى تاريخي
  https://alborsaanews.com/2026/11/30/2010248
  > دفعت تنفيذات كبيرة على سهمي المصرية للاتصالات والشرقية للدخان قيم التداول بالبورصة المصرية إلى مستوى تاريخي، بعدما استحوذ السهمان على تعاملات بقيمة إجمالية بلغت نحو 7 مليارات جنيه، بواقع 4.6 مليار جنيه للمصرية للاتصالات و2.4 مليار جنيه للشرقية للدخان، لتسجل السوق تداولات إجمالية بلغت 17.9 مليار جنيه خلال جلسة الإثنين.
## EFIH  (2 leads)
- Mon 30 Nov | بوابة التكنولوجيا المالية | «الأهلي فاروس» يرفع السعر المستهدف لسهم «إي فاينانس» إلى 34.3 جنيه.. ويتوقع صعوده 38%
  https://www.fintechgate.net/258899
  > «الأهلي فاروس» يرفع السعر المستهدف لسهم «إي فاينانس» إلى 34.3 جنيه..
- Mon 30 Nov | المصري اليوم | «إي فاينانس» للاستثمارات المالية: 150 مليون دولار استثمارات خلال 3 سنوات
  https://www.almasryalyoum.com/news/details/4424480
  > «إي فاينانس» للاستثمارات المالية: 150 مليون دولار استثمارات خلال 3 سنوات
## EMFD  (6 leads)
- Tue 01 Dec | آراب فاينانس | Emaar Misr’s consolidated profits hike 157.5% YoY in Q1 2024
  https://www.arabfinance.com/en/news/14671
  (page: only 13 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Tue 01 Dec | آراب فاينانس | Emaar Misr sees 119.2% YoY leap in consolidated profits in H1 2024
  https://www.arabfinance.com/en/news/17374
  (page: only 15 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Tue 01 Dec | آراب فاينانس | Emaar Misr’s consolidated profits inch up 3.8% YoY in 2023
  https://arabfinance.com/en/news/12506
  (page: only 13 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Tue 01 Dec | آراب فاينانس | Emaar Misr’s Sky Tower partners with Golden Coast for Red Sea tourism project
  https://arabfinance.com/en/news/22566
  (page: only 16 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Tue 01 Dec | آراب فاينانس | Emaar Misr’s EGM OKs acquiring stakes in Albro North Coast, Skytower
  https://arabfinance.com/en/news/16631
- Mon 30 Nov | آراب فاينانس | إعمار مصر تُقر زيادة رأس المال للاستحواذ على البرو نورث كوست
  https://arabfinance.com/ar/news/21531
## BQDC  (8 leads)
- Wed 02 Dec | التعمير | بنك القاهرة يقدم 9 خدمات مجانًا بمناسبة اليوم العالمي لذوي الهمم
  https://eltaameer.com/archives/488206
  > *العروض تشمل فتح الحسابات وإصدار البطاقات والخدمات الرقمية والمحافظ الإلكترونية.. وإعفاءات تصل إلى 100% من المصاريف الإدارية للقروض
- Tue 01 Dec | بوابة الشروق | رئيس وحدة الشركات المملوكة للدولة: طرح بنك القاهرة لم يضغط على السيولة بالبورصة المصرية
  https://www.shorouknews.com/mobile/news/view.aspx?cdate=01122026&id=47c71c1e-050a-41bc-99dd-96b09f5e2999
  > قال هاشم السيد، مساعد رئيس الوزراء والرئيس التنفيذي لوحدة الشركات المملوكة للدولة، إنه لم يحدث ضغط على السيولة بالبورصة المصرية بسبب طرح بنك القاهرة. جاء ذلك خلال كلمته، ضمن فعاليات مؤتمر جريدة حابى السنوي الثامن بعنوان "اقتصاد جديد".
- Tue 01 Dec | بوابة المصرف | حسابات مجانية وإعفاءات تصل إلى 100%.. بنك القاهرة يطلق عروض ديسمبر
  https://www.almasraf.news/حسابات-مجانية-وإعفاءات-تصل-إلى-100-بنك-ال/
  > أعلن بنك القاهرة إتاحة حزمة من الخدمات المصرفية المجانية والإعفاءات من المصاريف الإدارية ضمن فعاليات الشمول المالي للأشخاص ذوي الهمم . وتستمر العروض من الثلاثاء 1 ديسمبر حتى 15 ديسمبر 2026، تحت رعاية البنك المركزي المصري. كما تتضمن إعفاءات من المصاريف الإدارية لبعض القروض تصل إلى 100%، وفق الفئات المحددة لكل منتج.
## EGAL  (4 leads)
- Tue 01 Dec | آراب فاينانس | 60% نموًا في أرباح مصر للألومنيوم المُعدلة بنهاية يونيو 2024
  https://www.arabfinance.com/ar/news/18750
  (page: only 13 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Tue 01 Dec | آراب فاينانس | Egyptalum, Scatec's arm to build $650M solar plant for Nagaa Hammadi Complex
  https://www.arabfinance.com/en/news/26412
  (page: only 15 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Tue 01 Dec | آراب فاينانس | Egypt Aluminum’s profits hike 60% YoY in FY2023/24
  https://www.arabfinance.com/en/news/18745
  (page: only 11 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## AMOC  (3 leads)
- Mon 30 Nov | آراب فاينانس | أموك تضاعف أرباحها وتحقق 3.474 مليار جنيه بنهاية سبتمبر 2026
  https://arabfinance.com/ar/news/newdetails/أموك-تضاعف-أرباحها-وتحقق-3و474-مليار-جنيه-بنهاية-سبتمبر-2026
  (page: only 13 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Mon 30 Nov | آراب فاينانس | AMOC’s consolidated profit rises 5% YoY in 9 months
  https://www.arabfinance.com/en/news/24720
  (page: only 12 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Mon 30 Nov | آراب فاينانس | AMOC’s consolidated profits inch down 2.6% YoY in H1 FY2024/25
  https://arabfinance.com/en/news/22029
  (page: only 13 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## SKPC  (8 leads)
- Tue 01 Dec | آراب فاينانس | سيدي كرير للبتروكيماويات تستهدف 1.64 مليار جنيه أرباح خلال 2025
  https://www.arabfinance.com/ar/news/21513
  (page: only 13 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Mon 30 Nov | Investing.com | Sidi Kerir delays tighten prompt oil supply but broader impact hinges on pattern
  https://www.investing.com/news/commodities-news/sidi-kerir-delays-tighten-prompt-oil-supply-but-broader-impact-hinges-on-pattern-93CH-5056408
  (page: did not load (403))
- Mon 30 Nov | آراب فاينانس | سيدي كرير للبتروكيماويات تقرر توزيع 50 قرشاً للسهم نهاية ديسمبر
  https://arabfinance.com/ar/news/newdetails/سيدي-كرير-للبتروكيماويات-تقرر-توزيع-50-قرشاً-للسهم-نهاية-ديسمبر
  (page: only 13 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## EFID  (2 leads)
- Tue 01 Dec | آراب فاينانس | إيديتا تطلق منتجها الجديد مولتو فورني
  https://arabfinance.com/ar/news/8167
  (page: only 9 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Mon 30 Nov | آراب فاينانس | Edita launches HOHOs family roll at EGP 18
  https://arabfinance.com/en/news/22032
  (page: only 11 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## AAPL  (8 leads)
- Tue 01 Dec | The Motley Fool | Is Apple the Safe Haven in This AI Sell-Off?
  https://www.fool.com/investing/2026/12/01/is-apple-the-safe-haven-in-this-ai-sell-off/
  > Most stocks associated with AI had a rough October and November. Few escaped the widespread sell-off, but there is one big tech stock in particular that is holding strong: Apple (AAPL -0.79%).
- Tue 01 Dec | Seeking Alpha | Apple: Margin Pressure And High Memory Costs Are Temporary (NASDAQ:AAPL)
  https://seekingalpha.com/article/4973581-apple-margin-pressure-and-high-memory-costs-are-temporary
  (page: did not load (403))
- Tue 01 Dec | Trefis | What Could Derail Apple Stock Near Its High?
  https://www.trefis.com/stock/aapl/articles/630152/what-could-derail-apple-stock-near-its-high/2026-12-01
  > What Could Derail Apple Stock Near Its High? If you own Apple, the stock has had a very good year. It returned about 28% with dividends over the past year, and at Monday’s close of $354 it sat just below its highest close of the year.
## MSFT  (8 leads)
- Wed 02 Dec | www.tokenpost.com | OKX Adds USDC Pairs for Tokenized Berkshire, Microsoft Shares
  https://www.tokenpost.com/news/business/66695
  > OKX announced new USDC trading pairs for tokenized Berkshire Hathaway and Microsoft shares, adding two equity-linked markets to its exchange as trading is scheduled to begin Dec. The xBRKB/USDC and xMSFT/USDC pairs are scheduled to begin trading on Dec.
- Wed 02 Dec | Coingecko | Microsoft (Securitize Tokenized Stock) Price: MSFT/USD Live Price Chart, Market Cap & News Today
  https://www.coingecko.com/en/coins/microsoft-securitize-tokenized-stock
  > Microsoft (Securitize Tokenized Stock) Price Chart (MSFT) | 1h | 24h | 7d | 14d | 30d | 1y | Microsoft (Securitize Tokenized Stock) Statistics | Market Cap | $0.00 | | Market Cap / FDV | 0 | | 24 Hour Trading Vol | $0.00 | | 24h Range | $475.46 – $475.46 |
- Wed 02 Dec | Seeking Alpha | Microsoft Outlook outage seen costing up to $500M (MSFT:NASDAQ)
  https://seekingalpha.com/news/4678459-microsoft-outlook-outage-seen-costing-up-to-500m
  (page: did not load (403))
- Wed 02 Dec | FXLeaders | AMZN Stock Resumes Uptrend as Amazon AWS Challenges Microsoft on Lower Costs With New Ergo Model, Custom Chips and Office Tools
  https://www.fxleaders.com/news/2026/12/01/amzn-stock-resumes-uptrend-as-amazon-aws-challenges-microsoft-on-lower-costs-with-new-ergo-model-custom-chips-and-office-tools/
  > AMZN Stock Resumes Uptrend as Amazon AWS Challenges Microsoft on Lower Costs With New Ergo Model, Custom Chips and Office Tools Amazon is expanding its enterprise technology with a new model, specialised chips and productivity applications, aiming to lower operating costs for businesses while strengthening AWS's position against Microsoft and other competitors.
- Wed 02 Dec | Yahoo Finance | Satya Nadella’s Microsoft Offered 60,000 Employees a Buyout. A 57-Year-Old Who Takes It Could Owe $9,000 for Rolling Her $1 Million 401(k) Into an IRA
  https://finance.yahoo.com/markets/stocks/articles/satya-nadella-microsoft-offered-60-021300316.html
- Wed 02 Dec | BigGo Finance | Outlook Outage's Cost Comes Into Focus as Microsoft Admits Microsoft 365 Commercial Cloud Revenue Took Nearly $500 Million Hit
  https://finance.biggo.com/news/e2c46cb2-df78-4603-923c-704ff3de474e
- Wed 02 Dec | Neowin | Microsoft shares what new Excel Dot & Entity functions are
  https://www.neowin.net/news/microsoft-shares-what-new-excel-dot--entity-functions-are/
- Tue 01 Dec | Yahoo Finance | Microsoft Stock Is Now Down for 2026. Here's Where I Stand on It.
  https://finance.yahoo.com/markets/stocks/articles/microsoft-stock-now-down-2026-233902996.html
## NVDA  (8 leads)
- Wed 02 Dec | www.equiti.com | Nvidia faces US scrutiny over Huang testimony and China chip exports
  https://www.equiti.com/sc-en/news/stock-market/nvidia-jensen-huang-congress-testimony-china-chip-export-risks/
  (page: did not load (403))
- Wed 02 Dec | The Motley Fool | Should You Buy Nvidia Stock as CEO Jensen Huang Testifies Before Congress?
  https://www.fool.com/investing/2026/12/02/should-you-buy-nvidia-stock-as-ceo-jensen-huang-testifies-before-congress/
  > - Nvidia’s CEO, Jensen Huang, is appearing before Congress to address questions surrounding his relationship with an alleged Chinese intelligence asset. - Meanwhile, the company’s financial results remain strong, and the industry’s trajectory looks promising. - Amid the turmoil of recent developments, Nvidia's stock still looks like a bargain.
- Wed 02 Dec | www.trendingtopics.eu | Cerebras Stock Jumps 17% After Nvidia Deal
  https://www.trendingtopics.eu/cerebras-stock-nvidia-deal-17-percent/
  > If you can’t beat Nvidia, join Nvidia, and Wall Street applauds. Shares of Cerebras Systems closed at $116.77 (around €105) on Nasdaq on Tuesday, up 17.3 percent. During the day, they climbed as high as $128.17, almost 29 percent above Monday’s close. chipmaker a market value of around $28 billion (around €25 billion).
- Wed 02 Dec | Forbes Middle East | Jensen Huang's Net Worth Rises $4B As Nvidia Stock Gains
  https://forbesmiddleeast.com/billionaires/world-billionaires/jensen-huangs-fortune-grows-over-$4-billion-tuesday-as-he-testifies-before-congress
  (page: only 0 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Wed 02 Dec | AOL.com | Is Nvidia Stock a Buy as the White House Reportedly Eyes a Stake in the Company?
  https://www.aol.com/articles/nvidia-stock-buy-white-house-050701000.html
- Wed 02 Dec | Yahoo Finance | NOK Stock Kicks Off December With A Pop — Nokia, Nvidia Push AI-RAN Forward With Real-World Physical AI Trials
  https://finance.yahoo.com/technology/ai/articles/nok-stock-kicks-off-december-043449910.html
- Wed 02 Dec | Bloomberg.com | Nvidia’s Huang Accused of ‘Willful Blindness’ by US Lawmakers
  https://www.bloomberg.com/news/articles/2026-12-01/nvidia-s-jensen-huang-arrives-on-capitol-hill-for-questioning
- Wed 02 Dec | Investor's Business Daily | Tech Futures Fall: Top Lawmaker Rips Nvidia CEO; Buffett Dies At 96
  https://www.investors.com/market-trend/stock-market-today/dow-jones-futures-nvidia-bloom-energy-lead-ai-rebound-okta/
## AMZN  (8 leads)
- Wed 02 Dec | Seeking Alpha | Amazon's AI Spending May Slow, Then Grow Strongly Again (Rating Upgrade)
  https://seekingalpha.com/article/4973814-amazons-stock-ai-spending-may-slow-then-grow-strongly-again
  (page: did not load (403))
- Wed 02 Dec | شبكة تواصل الإخبارية | Amazon's Holiday Quarter Could Be Its Biggest Ever. Here's Why I'd Buy the Stock Before 2027.
  https://twaslnews1.twaslnews.com/8653755/
  (page: did not load (403))
- Wed 02 Dec | The Times of India | Jeff Bezos’ ex-wife MacKenzie Scott who sold half of her Amazon shares has over the years helped write a
  https://timesofindia.indiatimes.com/technology/tech-news/jeff-bezos-ex-wife-mackenzie-scott-who-sold-half-of-her-amazon-shares-has-over-the-years-helped-write-a-donation-playbook-that-snap-founder-evan-spiegel-is-following-has-e
  > Snap co-founder Evan Spiegel has joined a philanthropic movement popularised by Amazon founder Jeff Bezos’ ex-wife MacKenzie Scott, whose donations have helped turn medical debt cancellation into a major charitable cause.
## GOOGL  (8 leads)
- Wed 02 Dec | Investing.com | Cathie Wood’s ARK adds Alphabet stock, trims Palantir
  https://www.investing.com/news/company-news/cathie-woods-ark-adds-alphabet-stock-trims-palantir-93CH-5060129
  (page: did not load (403))
- Wed 02 Dec | Around Prague | Alphabet Shares Hold Monday’s Rally: What Investors Face This Week
  https://aroundprague.cz/en/news/us/alphabet-shares-hold-mondays-rally-what-investors-face-this-week
  (page: did not load (403))
- Tue 01 Dec | Yahoo Finance UK | Alphabet Inc Stock Futures,Dec- (SGOOGZ26.CME) futures chain
  https://uk.finance.yahoo.com/quote/SGOOGZ26.CME/futures/
  (page: did not load (404))
## META  (8 leads)
- Wed 02 Dec | Kalkine Media | What Does the EU Content Decision Mean for Meta (NASDAQ:META) Now?
  https://kalkinemedia.com/us/stocks/communication/what-does-the-eu-content-decision-mean-for-meta-nasdaqmeta-now
  > - EU accepts Meta's commitments - Pledges now legally binding (NASDAQ:META) Communication Services Meta Platforms Inc. (NASDAQ:META) 647.97 USD 0.000 0.000% Last Updated at: 2026-12-01T21:00:00Z cleared a notable piece of European regulatory uncertainty after the European Commission accepted its commitments under the Digital Services Act and made them legally binding.
- Wed 02 Dec | GuruFocus | (META) Meta Builds IRL App for Discovering Local Events
  https://www.gurufocus.com/news/9234463/meta-meta-builds-irl-app-for-discovering-local-events
  (page: did not load (403))
- Wed 02 Dec | ad-hoc-news.de | Meta Platforms stock slips to EUR 590.70, down 1.34%
  https://www.ad-hoc-news.de/boerse/news/vorboerse/meta-platforms-stock-slips-to-eur-590-70-down-1-34/70574663
  > Meta's investor portal highlights Q3 2026 earnings materials. On Xetra, the stock closed at EUR 598.70 on Tuesday, December 1, 2026. - The portal links to Meta for Business, Meta Ads Guide and developer resources.
- Wed 02 Dec | TipRanks | SET Temporarily Posts P Sign on META Under Auto Pause
  https://www.tipranks.com/news/company-announcements/set-temporarily-posts-p-sign-on-meta-under-auto-pause
  (page: did not load (403))
- Tue 01 Dec | MarketBeat | Meta Platforms (NASDAQ:META) Stock Jumps 2.3% Following Analyst Upgrade
  https://www.marketbeat.com/instant-alerts/price-meta-platforms-nasdaq-meta-stock-jumps-23-following-analyst-upgrade-2026-12-01/
- Tue 01 Dec | TipRanks | Meta Platforms Stock Rises as Scotiabank Upgrades to Buy, Says “Risk/Reward Has Changed”
  https://www.tipranks.com/news/meta-platforms-stock-rises-as-scotiabank-upgrades-to-buy-says-risk-reward-has-changed
- Tue 01 Dec | Pluang | Meta’s $299 Muse Charm AI device goes on sale t...
  https://pluang.com/en/news-feed/perangkat-ai-meta-muse-charm-resmi-dijual
- Tue 01 Dec | JournalArta | Meta stock price closes at $647.97 after analyst upgrade
  https://journalarta.com/en/2026/12/02/meta-stock-closes-at-647-97-after-scotiabank-upgrade/
## TSLA  (8 leads)
- Wed 02 Dec | Coinpedia | Tesla Stock Valuation: Is 194x Earnings Too High As Robotaxi Rivals Multiply?
  https://coinpedia.org/crypto-live-news/tesla-stock-valuation-is-194x-earnings-too-high-as-robotaxi-rivals-multiply/
  > Writer by choice, CryptoCurrency Writer, and Researcher by chance. Currently, focusing on financial news and analysis, as well as cryptocurrency news and data. Dec 2, 2026 07:23 UTC Tesla’s sky-high valuation is coming under fresh scrutiny as rival companies race to launch driverless taxis.
- Wed 02 Dec | Yahoo Finance | Tesla and SpaceX Are Reportedly in Merger Talks. Here's Which Stock I'd Rather Own Ahead of a Deal.
  https://finance.yahoo.com/markets/stocks/articles/tesla-spacex-reportedly-merger-talks-070702527.html
  > Tesla (NASDAQ:TSLA) and Space Exploration Technologies (NASDAQ:SPCX) are moving closer to an all-stock merger, according to The Wall Street Journal. One of the biggest hurdles in the negotiations reportedly is determining how many SpaceX shares Tesla investors would get in exchange for their shares.
- Wed 02 Dec | Stocktwits | Cathie Wood’s ARK Sells Tesla And Buys SpaceX — Tesla Influencer Says A Merger Could Put 5 Musk Bets In One Stock
  https://stocktwits.com/news-articles/markets/equity/cathie-wood-ark-sells-tesla-buys-spacex-influencer-merger-5-musk-bets-one-stock/cN5TIoYR9Yo
  > Cathie Wood’s ARK Investment Management cut its Tesla stake and added SpaceX on Tuesday as merger talks put a larger prospect in view for investor Alexandra Merz, pointing to one stock spanning Tesla’s Cybercab and Optimus alongside SpaceX’s Starlink, orbital data centers and Grok.
- Wed 02 Dec | TIKR.com | Musk Says FSD V15’s Leap Is “25 Times,” Not 25%. Tesla’s Robotaxi Rivals Should Pay Attention
  https://www.tikr.com/blog/musk-says-fsd-v15s-leap-is-25-times-not-25-teslas-robotaxi-rivals-should-pay-attention
  > - Elon Musk says FSD V15 is a 25x improvement over V14, and Tesla’s release notes tie that figure to its critical intervention rate. - Tesla hasn’t published the crash data that would show whether V15 is 25x safer.
- Wed 02 Dec | TIKR.com | Musk Calls the 800 Million Parts Behind Tesla’s Optimus Factory a “Staggering Number.” Tesla’s Capex Will Feel It
  https://www.tikr.com/blog/musk-calls-the-800-million-parts-behind-teslas-optimus-factory-a-staggering-number-teslas-capex-will-feel-it
- Wed 02 Dec | TIKR.com | Gary Black Warns Self-Driving Is Becoming “More of a Commodity.” That’s a Problem for Tesla’s 194x P/E
  https://www.tikr.com/blog/gary-black-warns-self-driving-is-becoming-more-of-a-commodity-thats-a-problem-for-teslas-168x-p-e
- Wed 02 Dec | Benzinga | Tesla SpaceX Merger: Gary Black Says There’s Only One Deal That Makes Mathematical Sense
  https://www.benzinga.com/markets/tech/26/12/63778772/tesla-spacex-merger-gary-black-says-only-one-deal-makes-mathematical-sense
- Wed 02 Dec | Nasdaq | Tesla, SpaceX, and Rocket Lab Stock: Only 1 Is a Buy to Me
  https://www.nasdaq.com/articles/tesla-spacex-and-rocket-lab-stock-only-1-buy-me
## JPM  (8 leads)
- Wed 02 Dec | Investing.com UK | RB Global stock initiated at Overweight by JPMorgan with $120 price target
  https://uk.investing.com/news/stock-market-news/rb-global-stock-initiated-at-overweight-by-jpmorgan-with-120-price-target-93CH-5012789
  (page: did not load (403))
- Wed 02 Dec | Investing.com | MTU Aero Engines stock rating cut by JPMorgan on GTF engine repair costs
  https://www.investing.com/news/analyst-ratings/mtu-aero-engines-stock-rating-cut-by-jpmorgan-on-gtf-engine-repair-costs-93CH-5060429
  (page: did not load (403))
- Wed 02 Dec | Invezz | JPMorgan recommends owning these 3 stocks for 2027
  https://invezz.com/news/2026/12/02/jpmorgan-recommends-owning-these-3-stocks-for-2027/
  > JPMorgan recommends owning these 3 stocks for 2027 Defense modernization is a multi-year spend cycle, and Mercury’s radar/electronic-warfare and secure-processing exposure plus long procurement backlogs should keep revenue visibility improving through fiscal 2027. JPMorgan’s focus call and $102 target fit a “execution + backlog conversion” setup.
## XOM  (8 leads)
- Wed 02 Dec | Business News Nigeria | ExxonMobil deploys Nobel Prize-linked technology to speed Nigeria's $1bn deepwater push
  https://businessday.ng/news/article/exxonmobil-deploys-nobel-prize-linked-technology-to-speed-nigerias-1bn-deepwater-push/
  > ExxonMobil’s Nigerian affiliate has put a proprietary resin technology with roots in Nobel Prize-winning research to work on a $1 billion deepwater project, in what the company says is a first for Nigeria and for the company worldwide.
- Wed 02 Dec | TradingView | Oil Market Midweek Wrap: Brent Rises Above $95, OPEC Delays 2027 Production Numbers, ExxonMobil To Boost Upstream Production
  https://www.tradingview.com/news/stocktwits:9f4e0c6f4094b:0-oil-market-midweek-wrap-brent-rises-above-95-opec-delays-2027-production-numbers-exxonmobil-to-boost-upstream-production/
  > Oil Market Midweek Wrap: Brent Rises Above $95, OPEC Delays 2027 Production Numbers, ExxonMobil To Boost Upstream Production President Donald Trump said in Washington, DC, on Tuesday that America was “not looking” for an agreement with Iran.
- Wed 02 Dec | GuruFocus | (XOM) ExxonMobil Sets 2027 Output and Spending Plans, Reaffirms 2030 Targets
  https://www.gurufocus.com/news/9234461/xom-exxonmobil-sets-2027-output-and-spending-plans-reaffirms-2030-targets
  (page: did not load (403))
## AVGO  (8 leads)
- Wed 02 Dec | MarketBeat | Broadcom (AVGO) Set to Release Quarterly Earnings on Wednesday
  https://www.marketbeat.com/instant-alerts/upcoming-broadcom-avgo-set-to-release-quarterly-earnings-on-wednesday-2026-12-02/
  > Broadcom (AVGO) Set to Release Quarterly Earnings on Wednesday - Broadcom is scheduled to report Q4 2026 results after market close on Wednesday, December 9, with analysts expecting earnings of $3.83 per share and revenue of $34.90 billion. The earnings call is scheduled for 5:00 p.m.
- Wed 02 Dec | FXLeaders | AVGO Recovery Gains Pace Ahead of Earnings on Broadcom-Google Partnerships Over Custom Chips
  https://www.fxleaders.com/news/2026/12/01/avgo-recovery-gains-pace-ahead-of-earnings-on-broadcom-google-partnerships-over-custom-chips/
  > AVGO Recovery Gains Pace Ahead of Earnings on Broadcom-Google Partnerships Over Custom Chips Broadcom stock recovery is gaining pace as potential long-term Google chip orders, expanding OpenAI projects and renewed analyst optimism support its outlook, although customer concentration, financing risks and rising competition remain important concerns. [Figures on the page: unaudited or preliminary; one quarter. Check which one each figure is.]
- Wed 02 Dec | BigGo Finance | Morgan Stanley Swaps Semiconductor Top Pick: Broadcom Ousts NVIDIA, Price Target Set at $505
  https://finance.biggo.com/news/d7dfe0db-9ece-4ad0-b352-ceb460880aca
  (page: did not load (URLError))
- Wed 02 Dec | TIKR.com | Morgan Stanley’s Mike Wilson: “The Next Leg of the Bull Market Is Beginning.” Broadcom, Not Nvidia, Leads It
  https://www.tikr.com/blog/morgan-stanleys-mike-wilson-the-next-leg-of-the-bull-market-is-beginning-broadcom-not-nvidia-leads-it?ref=tikrblog
  > - Morgan Stanley’s Mike Wilson called the chip correction over and added Broadcom, TSMC, ASML and Alphabet to its buy list, and its chip analyst made Broadcom the bank’s top pick over Nvidia. - The swap looks right: Broadcom stays clear of the China questions around Nvidia.
- Wed 02 Dec | Yahoo Finance | Broadcom Sees $21.7 Billion in Quarterly AI Chip Sales. What About Margins?
  https://finance.yahoo.com/technology/ai/articles/broadcom-sees-21-7-billion-001721827.html
- Tue 01 Dec | WEEX | Not Nvidia. Not Broadcom. This AI Infrastructure Stock Will Be 2027's Biggest Winner.
  https://www.weex.com/news/detail/not-nvidia-not-broadcom-this-ai-infrastructure-stock-will-be-2027s-biggest-winner-dfr6tlwgcp9xul92o3c1tzl0
- Tue 01 Dec | MarketBeat | Broadcom (NASDAQ:AVGO) Shares Up 5.4% - Here's Why
  https://www.marketbeat.com/instant-alerts/price-broadcom-nasdaq-avgo-shares-up-54-heres-why-2026-12-01/
- Tue 01 Dec | 재경일보 | Broadcom Shares Rise 5.4% Amid Broad Chip Rally and Upbeat AI Outlook : Business/Industry : JKN
  https://news.jkn.co.kr/editions/english/post/1138871
## BRK.B  (8 leads)
- Wed 02 Dec | The Loadstar | Berkshire Hathaway announces the passing of Warren Buffett
  https://theloadstar.com/berkshire-hathaway-announces-the-passing-of-warren-buffett/
  > Union Pacific + Norfolk – that Berkshire flier on Jim Vena's bathroom wall Everything behind a two-pager of discord For as little as £15 / month (£120/year), we can get you into the room where the big decisions are made.
- Wed 02 Dec | Morningstar | Warren Buffett’s Death Marks the End of an Era for Berkshire Hathaway and Its Shareholders
  https://global.morningstar.com/en-nd/stocks/warren-buffetts-death-marks-end-an-era-berkshire-hathaway-its-shareholders
  (page: only 0 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Wed 02 Dec | Seeking Alpha | Berkshire Hathaway’s statement and Greg Abel’s tribute to Warren Buffett (BRK.A:NYSE)
  https://seekingalpha.com/news/4678465-berkshire-hathaways-statement-and-greg-abels-tribute-to-warren-buffett
  (page: did not load (403))
## WMT  (8 leads)
- Wed 02 Dec | Investing.com Canada | Form 144 Walmart Inc. For: 2 December By Investing.com
  https://ca.investing.com/news/stock-market-news/form-144-walmart-inc-for-2-december-93CH-4989689
  (page: did not load (403))
- Wed 02 Dec | ad-hoc-news.de | Walmart stock gains 0.75% to EUR 118.36 before Xetra
  https://www.ad-hoc-news.de/boerse/news/vorboerse/walmart-stock-gains-0-75-to-eur-118-36-before-xetra/70574983
  > Walmart stock traded at EUR 118.36 on Lang & Schwarz at 08:26:13 CET on Wednesday, December 2, 0.75 percent above the Xetra close of Tuesday, December 1. On November 19, Walmart reported fiscal third-quarter revenue of USD 188.8 billion, up 5.2 percent from a year earlier, according to Walmart's earnings release. [Figures on the page: nine months; one quarter. Check which one each figure is.]
- Wed 02 Dec | The Shortcut | PS5 Pro restock: Walmart had it in stock the last two Wednesdays at 9pm ET, so be ready tonight
  https://www.theshortcut.com/p/ps5-pro-restock-walmart-wednesday-9pm
  > PS5 Pro restock: Walmart had it in stock the last two Wednesdays at 9pm ET, so be ready tonight Walmart had the $899 PS5 Pro in stock the last two Wednesdays, starting just after 9pm ET with a second wave around 9:20pm ET. Today's Wednesday, December 2, so tonight's the one I'm watching.
- Wed 02 Dec | Mashable | Cyber Monday PS5 and PS5 Pro deals: Check deals at Amazon, Walmart, Target, and Best Buy
  https://mashable.com/tech/cyber-monday-best-ps5-live-deals-2026
  > If you are trying to get your hands on a PlayStation 5 right now, the real win is not a discount — it is simply finding one in stock at standard retail price.
- Tue 01 Dec | MarketBeat | Walmart (NASDAQ:WMT) Stock Price Down 2.1% on Insider Selling
  https://www.marketbeat.com/instant-alerts/price-walmart-nasdaq-wmt-stock-price-down-21-on-insider-selling-2026-12-01/
- Tue 01 Dec | MarketBeat | Insider Selling: Walmart (NASDAQ:WMT) CTO Sells $4,386,718.48 in Stock
  https://www.marketbeat.com/instant-alerts/insider-insider-selling-walmart-nasdaq-wmt-cto-sells-438671848-in-stock-2026-12-01/
- Tue 01 Dec | Yahoo Finance | Walmart’s Core E-Commerce Breaks Even as CEO Bets on AI and Faster Delivery
  https://finance.yahoo.com/technology/ai/articles/walmart-core-e-commerce-breaks-221213302.html
- Tue 01 Dec | Stock Titan | Under a trading plan, Walmart (WMT) CTO Suresh Kumar sold 33,268 shares at $131.86 each.
  https://www.stocktitan.net/sec-filings/WMT/form-4-walmart-inc-insider-trading-activity-8a8240846dfa.html
## V  (8 leads)
- Tue 01 Dec | Investing.com Australia | Guggenheim initiates Visa stock coverage with Neutral rating By Investing.com
  https://au.investing.com/news/stock-market-news/guggenheim-initiates-visa-stock-coverage-with-neutral-rating-93CH-4802248
  (page: did not load (403))
- Tue 01 Dec | Investing.com Canada | Form 8K Visa Inc For: 1 December By Investing.com
  https://ca.investing.com/news/stock-market-news/form-8k-visa-inc-for-1-december-93CH-4989005
  (page: did not load (403))
- Tue 01 Dec | marketscreener.com | Visa Credit Processing Platform Selected by Arvest Bank
  https://www.marketscreener.com/news/visa-credit-processing-platform-selected-by-arvest-bank-ce7851dfd18ff221
  (page: did not load (403))
## ORCL  (8 leads)
- Wed 02 Dec | ad-hoc-news.de | Oracle stock at EUR 98.70, down 2.02% before Xetra
  https://www.ad-hoc-news.de/boerse/news/vorboerse/oracle-stock-at-eur-98-70-down-2-02-before-xetra/70574905
  > Oracle provides database technology, cloud infrastructure and enterprise applications. On Xetra, the stock closed at EUR 100.74 on Tuesday, December 1, 2026. Oracle outlook and business focus - The company is scheduled to report its next quarterly results after the market close on December 14, 2026.
- Wed 02 Dec | FourWeekMBA | Ellison’s Oracle Stake Has Lost $254B Since Its 2025 Peak
  https://fourweekmba.com/ai-ellisons-oracle-stake-has-lost-254b-since-its-2025-peak/
  (page: did not load (403))
- Wed 02 Dec | Livemint | RIP Oracle of Omaha: Even Warren Buffett incurred loss in stock market! 'Precision Castparts' lesson you must know
  https://www.livemint.com/market/stock-market-news/rip-oracle-of-omaha-even-warren-buffett-incurred-loss-in-stock-market-precision-castparts-lesson-you-must-know-11796188372682.html
  > RIP Oracle of Omaha: Ace investor and American billionnaire Warren Buffett passed away on Tuesday at the age of 96. When he died, the billionnaire investor was ranked 8th in the Bloomberg Billionnaires Index with a net worth of $158 billion.
## COST  (8 leads)
- Tue 01 Dec | Simply Wall St | What Costco Wholesale Holders Bought Into
  https://simplywall.st/stocks/us/consumer-retailing/nasdaq-cost/costco-wholesale/news/what-costco-wholesale-holders-bought-into
  > If Costco Wholesale sat on your watchlist instead of in your account, the result may feel painful. For Costco Wholesale shareholders, the return from the start of the year was 30.7%, including dividends. The gain is clear, the harder part is working out what might have flagged that potential back on 1 January 2026.
- Tue 01 Dec | JournalArta | Costco stock price today
  https://journalarta.com/en/2026/12/02/costco-stock-slips-to-1074-89-ahead-of-december-earnings/
  > Costco stock slips to $1,074.89 ahead of December earnings Costco shares eased 0.45% as attention turned to November sales and fiscal first-quarter earnings, with the stock still above its 50-day average. Costco Wholesale stock may face a test of its recent strength as investors look toward the retailer’s December earnings report.
- Tue 01 Dec | TradingView | Costco Stocks Move Lower Ahead of December 10 Earnings
  https://www.tradingview.com/news/gurufocus:edf75baf6094b:0
  > Costco Stocks Move Lower Ahead of December 10 Earnings Costco Wholesale COST shares moved lower by 0.39% to $1,075.50 at 11:10 a.m. ET in regular trading on Tuesday, December 1, as the warehouse club heads into fiscal first-quarter results after the close on December 10. The quarter ended November 30.
## NFLX  (8 leads)
- Wed 02 Dec | Pirates and Princesses | Disney stock hits a 4-year high, closing in on Netflix’s value
  https://piratesandprincesses.net/disney-stock-hits-a-4-year-high-closing-in-on-netflixs-value/
  > Disney stock closed at $130.98 on Dec. 1, its best finish since April 2022. Its market value is now within about 10% of Netflix’s, and options traders are betting on more gains. Shares of The Walt Disney Company closed at $130.98 on Tuesday, Dec.
- Wed 02 Dec | BGNES | Disney Shares Surge More Than 40%, Bringing Company Close to Netflix
  http://www.bgnes.com/economy/disney-shares-surge-more-than-40-bringing-company-close-to-netflix
  > For years, the happiest place on Earth has been anything but happy for investors. However, a recent rally in Disney shares has brought the entertainment giant closer to a once-unthinkable milestone: matching Netflix's market valuation.
- Tue 01 Dec | Traders Union | Disney shares approach Netflix valuation gap as options traders add bullish bets
  https://tradersunion.com/news/stocks/show/4496198-disney-netflix-valuation-gap-bullish-bets/
  (page: did not load (403))
## INTC  (8 leads)
- Wed 02 Dec | FinanceFeeds | Intel Stock $62.54: INTC Slips 3% Overnight After Marvell
  https://financefeeds.com/intel-intc-stock-62-wednesday-slips-overnight-after-marvell-bull-65-bear-59/
  > - Latest close: $62.54 on Tuesday 1 December, up $3.34 or 5.64 percent; range $59.64-$63.08 on volume of 102.9 million shares (Yahoo Finance). - Overnight: $60.48 at 1:44 a.m. ET Wednesday, down 3.29 percent from the close (Yahoo Finance overnight session).
- Wed 02 Dec | Yahoo Finance | Intel’s Custom Chip Run Rate Tops $5B Under CEO Lip-Bu Tan — Now It’s Coming For Arm’s Server Chip Designs
  https://finance.yahoo.com/technology/articles/intel-custom-chip-run-rate-051210407.html
  > - Intel's custom chip run rate topped $5 billion, up from $200 million when Lip-Bu Tan joined. Networking chips account for most sales. Intel could earn more by manufacturing and packaging the chips it designs. - Intel expects to more than double Granite Rapids capacity in 2027 and still fall short of demand.
- Wed 02 Dec | TIKR.com | Intel Soars 6% as Chip Stocks Rebound From November Rout and Trump Eyes Nvidia Stake
  https://www.tikr.com/blog/intel-soars-6-as-chip-stocks-rebound-from-november-rout-and-trump-eyes-nvidia-stake
  > - Intel stock rose 6% today as chip stocks, AMD among them, bounced back from a rough November. - A report that Trump floated a government stake in Nvidia lifted Intel and GlobalFoundries, which Washington already partly owns.
- Wed 02 Dec | Yahoo Finance | Intel Sees Data Center Chip Shortage Lasting Into 2027 Despite Capacity Push
  https://finance.yahoo.com/technology/articles/intel-sees-data-center-chip-001406412.html
  > - Interested in Intel Corporation? Here are five stocks we like better. - Data center chip shortages are expected to persist through the first half of 2027, despite Intel's plans to more than double Granite Rapids capacity; supply may not catch up with demand until 2028. [Figures on the page: first half; one quarter. Check which one each figure is.]
- Tue 01 Dec | FinancialContent | FinancialContent - INVESTOR ALERT: Pomerantz Law Firm Reminds Investors with Losses on their Investment in Intel Corporation of Class Action Lawsuit and Upcoming Deadlines – INTC
  https://markets.financialcontent.com/stocks/article/gnwcq-2026-12-1-investor-alert-pomerantz-law-firm-reminds-investors-with-losses-on-their-investment-in-intel-corporation-of-class-action-lawsuit-and-upcoming-deadlines-intc
- Tue 01 Dec | GlobeNewswire | INTC INVESTOR ALERT: Intel Corporation Investors with
  https://www.globenewswire.com/news-release/2026/12/01/3413556/32716/en/intc-investor-alert-intel-corporation-investors-with-substantial-losses-encouraged-to-contact-hagens-berman-before-jan-12th-deadline-in-securities-class-acti
- Tue 01 Dec | markets.businessinsider.com | Knight Intel Introduces Commercial Financial Intelligence Infrastructure as Central Banks Advance Machine-Readable Trust
  https://markets.businessinsider.com/news/stocks/knight-intel-introduces-commercial-financial-intelligence-infrastructure-as-central-banks-advance-machine-readable-trust-1036814923
- Tue 01 Dec | TweakTown | Intel is swapping the stock coolers on its 14th Gen non-K chips with larger RH3 and RM3 designs
  https://www.tweaktown.com/news/115040/intel-is-swapping-the-stock-coolers-on-its-14th-gen-non-k-chips-with-larger-rh3-and-rm3-designs/index.html
## LLY  (8 leads)
- Wed 02 Dec | Kalkine Media | Why Is Eli Lilly (NYSE:LLY) Betting on AI-Designed Antibody Research?
  https://kalkinemedia.com/us/stocks/healthcare/why-is-eli-lilly-nyselly-betting-on-ai-designed-antibody-research
  > - Biolojic collaboration signed - Equity stake and royalties included Eli Lilly and Company (NYSE:LLY) Healthcare Eli Lilly and Company (NYSE:LLY) 1376.94 USD -1.160 0.084% Last Updated at: 2026-12-01T21:04:00Z opened December with a deal that says as much about where the Indianapolis drugmaker is heading as where it has been.
- Wed 02 Dec | Investing.com UK | Form 4 Eli lilly For: 2 December By Investing.com
  https://uk.investing.com/news/stock-market-news/form-4-eli-lilly-for-2-december-93CH-5012666
  (page: did not load (403))
- Wed 02 Dec | Yahoo Finance | Eli Lilly (LLY) Funds New Treatments as Drug Demand Expands
  https://finance.yahoo.com/healthcare/articles/eli-lilly-lly-funds-treatments-035652557.html
  > Eli Lilly and Company (NYSE:LLY) is seventh on our list of 10 Best Quality Stocks to Buy and Hold for the Next 10 Years. A company's ability to sustain earnings matters when the intended holding period stretches across a decade. Developed in 2013 and published in 2019, its framework covered profitability, growth, safety and payout.
Read 77 lead pages for you (logged in the research log); open a page only where the excerpt is not enough.
