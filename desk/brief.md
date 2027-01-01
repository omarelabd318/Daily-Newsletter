# Desk brief, Friday, January 1, 2027

Built by run_data.py. Work for the run, not for publication.

## Steps
- **intraday**: FAILED in 420s (GitHub Actions). STOPPED after 420s
    STOPPED after 420s
- **rates**: ok in 1s (GitHub Actions). Rates: VIX to 2026-12-31 (17.69).
- **valuation**: FAILED in 240s (GitHub Actions). STOPPED after 240s
    STOPPED after 240s
- **movers**: ok in 134s (GitHub Actions). Market values: 21 of 39 updated
- **calendar**: ok in 0s (GitHub Actions). 2027-03-17 SWDY results  2026-12-31
- **indicators**: ok in 0s (GitHub Actions). indicators: 49 series; EGX30 mixed, RSI 57.8
- **fairvalue**: ok in 1s (GitHub Actions). fair value: 55 stocks, k 16.6%, median P/E 9.6; cheapest ENGC +125%, AMOC +96%, MASR +90%; dearest MOIN -62%, BTFH -64%, ARAB -76%
- **views**: ok in 0s (GitHub Actions). WARNING 2026-12-06-brent-below-100: due 2026-12-31 but its track cannot decide it: judge it by hand.
- **results**: ok in 52s (GitHub Actions). 
- **news**: ok in 153s (GitHub Actions). 
- **leads**: ok in 196s (GitHub Actions). 
- **sources**: english.mubasher.info: 47 failed, 0 needed a retry (fetch_intraday.py, fetch_valuation.py, fetch_movers.py); query2.finance.yahoo.com: 2 failed, 0 needed a retry (fetch_intraday.py); api.nasdaq.com: 29 failed, 0 needed a retry (fetch_intraday.py, fetch_valuation.py, fetch_movers.py); home.treasury.gov: 1 failed, 0 needed a retry (fetch_rates.py); data.sec.gov: 7 failed, 0 needed a retry (results_due.py); news.google.com: 1 failed, 25 needed a retry (stock_news.py).

## Since the last desk (2026-12-31, closes as of 2026-12-30)
- EGX sessions to cover: 2026-12-31. Flows still missing for: 2026-12-31 (add each to desk/flows.json, with its links).
- News leads reach back 2 days. Write the sections, stories and stock news across every session since the last desk, not only the latest one; the movers of the sessions in between are under "missed" below.

## What moved (latest close against the one before)
- EGX30 51,328.80 (+0.58%); EGX70 EWI 16,942.30 (-0.16%); USD/EGP 53.38 (-0.32%); Gold 21K 5,600.00 (+0.90%); Brent 90.33 (+7.13%); S&P 500 7,265.61 (-0.90%); Nasdaq 24,493.17 (-0.96%); Bitcoin 49,519.00 (-3.09%)
- Desk stocks that moved 3% or more (each needs its leads opened and a stock line in the research log): none.
- Trend and momentum worth a mention (description only, never a reason on its own):
    - SWDY: No clear trend: 2.5% below its 50-day average and 9.0% above the 200-day; RSI 45, neither stretched nor washed out; momentum turned up today (MACD crossed its signal line).

## Movers that still need a reason (top five each way, 5% or more)
- EGX MIPH (Minapharm Pharmaceuticals) +11.5%; EGX INFI (Ismailia National Food Industries) +8.9%; EGX HBCO (Heibco for Commercial Investments & Real Estate Development) +6.6%; EGX MPCO (Mansourah Poultry) +6.5%; EGX VALU (U Consumer Finance) +6.2%; US FCX (Freeport-McMoRan) +12.5%; US FTAI (FTAI Aviation) -6.2%; US ANT (Anthropic, PBC) -5.7%

Leads for them (open before using; never guess a reason):
```
EGX: Mubasher's list failed (HTTP Error 401: Unauthorized); reading the session from TradingView
EGX: 2026-12-31 (TradingView's closes; Mubasher's list refused), 200 stocks
EGX week and month: EGX stocks trading at least EGP 1m a day on average (206)
US: 2026-12-31, 832 companies
US week and month: US companies worth $10bn or more (831)
EGX30 heatmap: 2026-12-31, 31 members
US heatmap: 2026-12-31, 100 members
Market values: 21 of 39 updated

# EGX 2026-12-31
## MIPH +11.5%  Minapharm Pharmaceuticals
- no headlines found
## INFI +8.9%  Ismailia National Food Industries
- no headlines found
## HBCO +6.6%  Heibco for Commercial Investments & Real Estate Development
- no headlines found
## MPCO +6.5%  Mansourah Poultry
- no headlines found
## VALU +6.2%  U Consumer Finance
- no headlines found
## ARAB -4.5%  Arab Developers Holding
- no headlines found
## SPIN -4.0%  Alexandria Spinning & Weaving
- no headlines found
## ELEC -3.9%  Electro Cable Egypt
- no headlines found
## OIH -3.8%  Orascom Investment Holding
- no headlines found
## KABO -3.7%  El Nasr Clothing & Textiles
- no headlines found

# US 2026-12-31
## FCX +12.5%  Freeport-McMoRan
- Fri 01 Jan | The Globe and Mail | Why Freeport-McMoRan Stock Crushed it on Thursday
  https://www.theglobeandmail.com/investing/markets/stocks/FCX/pressreleases/9500120/why-freeport-mcmoran-stock-crushed-it-on-thursday/
  > - The company is by far the largest American copper miner. - It's responsible for roughly 60% of all domestic production. Freeport-McMoRan (NYSE:FCX) stock closed out 2026 on quite a high note. It closed Thursday, the year's last trading session, more than 12% higher.
- Thu 31 Dec | Yahoo Finance | Why Freeport-McMoRan Stock Crushed it on Thursday
  https://finance.yahoo.com/markets/stocks/articles/why-freeport-mcmoran-stock-crushed-235241157.html
  > Freeport-McMoRan (NYSE:FCX) stock closed out 2026 on quite a high note. Following President Trump's imposition of copper tariffs on foreign producers, the company's equity surged. It closed Thursday, the year's last trading session, more than 12% higher.
- Thu 31 Dec | The Motley Fool | Why Freeport-McMoRan Stock Crushed it on Thursday
  https://www.fool.com/investing/2026/12/31/why-freeport-mcmoran-stock-crushed-it-on-thursday/
  > Freeport-McMoRan (FCX +12.53%) stock closed out 2026 on quite a high note. Following President Trump's imposition of copper tariffs on foreign producers, the company's equity surged. It closed Thursday, the year's last trading session, more than 12% higher.
- Thu 31 Dec | Barron's | Freeport-McMoRan, Micron, MSTR, Norwegian, United, Okta, and More Stocks That Explain Today’s Market
  https://www.barrons.com/articles/stock-movers-b9f1b811
  (page: did not load (401))
## SCCO +4.5%  Southern Copper
- Thu 31 Dec | GuruFocus | Southern Copper (SCCO) Modestly Undervalued: Intrinsic Value
  https://www.gurufocus.com/news/9277159/southern-copper-scco-modestly-undervalued-intrinsic-value
- Thu 31 Dec | GuruFocus | Too Late to Buy Southern Copper (SCCO) After 4.5% Rally?
  https://www.gurufocus.com/news/9277096/too-late-to-buy-southern-copper-scco-after-45-rally
- Thu 31 Dec | TOKENPOST | Southern Copper Shares Rise 5.69% in Thursday Trading
  https://www.tokenpost.com/news/investing/84844
- Thu 31 Dec | The Cryptonomist | Southern Copper stock gains 5.69% at $147.54
  https://en.cryptonomist.ch/2026/12/31/southern-copper-stock-gains-569/
## TECK +4.3%  Teck Resources Limited
- Thu 31 Dec | 재경일보 | Teck Resources Shares Rise More Than Four Per Cent in Toronto
  https://news.jkn.co.kr/editions/english/post/1217799
- Thu 31 Dec | AD HOC NEWS | Teck Resources stock gains after US sets copper import tariffs
  https://www.ad-hoc-news.de/boerse/news/corporate-news/teck-resources-stock-gains-after-us-sets-copper-import-tariffs/70714422
- Wed 30 Dec | Seeking Alpha | Teck Resources: No Discount Left For China or Chile (NYSE:TECK)
  https://seekingalpha.com/article/4981170-teck-resources-no-discount-left-for-china-or-chile
- Tue 29 Dec | kalkine.ca | Teck Resources Limited Class A in Focus: The TSX/TSXV Catalyst Investors Are Watching Next (TSX:TECK.A)
  https://kalkine.ca/news/mining/teck-resources-limited-class-a-in-focus-the-tsxtsxv-catalyst-investors-are-watching-next-tsxtecka
## BG +3.7%  Bunge Global SA
- Thu 31 Dec | GuruFocus | Bunge Global (BG) Modestly Undervalued: Intrinsic Value Analysis
  https://www.gurufocus.com/news/9277135/bunge-global-bg-modestly-undervalued-intrinsic-value-analysis
- Thu 31 Dec | GuruFocus | Bunge Global (BG) Jumps 3.7%, GF Score 78/100
  https://www.gurufocus.com/news/9277110/bunge-global-bg-jumps-37-gf-score-78100
- Thu 31 Dec | MarketWatch | Bunge Global S.A. stock outperforms competitors on strong trading day
  https://www.marketwatch.com/data-news/bunge-global-s-a-stock-outperforms-competitors-on-strong-trading-day-89cd5d02-674eb761cc95
- Thu 31 Dec | JournalArta | Bunge Stock Gets Buy Rating After 4.65% Monthly Drop
  https://journalarta.com/en/2026/12/31/bunge-gets-freedom-broker-buy-rating-as-shares-trail-the-market/
## CHRW +3.3%  C.H. Robinson Worldwide
- Fri 01 Jan | Yahoo Finance | C.H. Robinson Worldwide, Inc. (CHRW) Stock Forecasts
  https://finance.yahoo.com/research/reports/MS_0P000000YD_AnalystReport_1798764869000
- Thu 31 Dec | GuruFocus | C.H. Robinson Worldwide (CHRW) Jumps 3.3%, GF Score 77/100
  https://www.gurufocus.com/news/9277111/ch-robinson-worldwide-chrw-jumps-33-gf-score-77100
- Thu 31 Dec | Yahoo Finance | C.H. Robinson Worldwide (CHRW) Flags Higher Insurance Costs, Is Its 19% Undervalued View Still Convincing?
  https://finance.yahoo.com/markets/stocks/articles/c-h-robinson-worldwide-chrw-210812249.html
- Thu 31 Dec | Traders Union | C.H. Robinson shares surge almost 4% amid mixed technical indicators
  https://tradersunion.com/news/stocks/show/4928434-c-h-robinson-rises-3-67percent-today/
## FTAI -6.2%  FTAI Aviation
- Fri 01 Jan | Stock Traders Daily | FTAI Breaks Below $167.35 Support
  https://news.stocktradersdaily.com/news_release/52/FTAI_Movement_as_an_Input_in_Quant_Signal_Sets_010127014201_1798785722.html
  > Long Term Observation for FTAI Aviation Ltd. (FTAI) as of December 31, 2026 Long Term support at 167.35 was the most recent boundary tested and is holding. Since reclaiming, price has moved 13.99 points higher toward resistance at 198.73.
- Thu 31 Dec | GuruFocus | FTAI Aviation (FTAI) Falls 6.2%, GF Score 90/100
  https://www.gurufocus.com/news/9277109/ftai-aviation-ftai-falls-62-gf-score-90100
  (page: did not load (403))
- Thu 31 Dec | Quiver Quantitative | FTAI Aviation Slides 6.2% as Investors Weigh Recent Financing and Profit-Taking
  https://www.quiverquant.com/news/FTAI+Aviation+Slides+6.2%+as+Investors+Weigh+Recent+Financing+and+Profit-Taking
  > (FTAI) is down 6.2% today. Here is some analysis on what might have caused this price movement. This could be because investors are taking profits after a strong run and reassessing valuation, while also weighing FTAI’s recent debt financing and the execution risk tied to its long-term growth targets.
- Thu 31 Dec | Barron's | U.S. Indexes Decreased Thursday; FTAI Aviation Posted Biggest Loss
  https://www.barrons.com/articles/u-s-indexes-decreased-thursday-ftai-aviation-posted-biggest-loss-e6ababd1
  (page: did not load (401))
## ANT -5.7%  Anthropic, PBC
- Fri 01 Jan | Yahoo! Finance Canada | Anthropic, PBC Class A Common Stock (ANT) Stock Price, News, Quote & History
  https://ca.finance.yahoo.com/quote/ANT/
  > - Previous Close  153.37 - Bid 141.38 x 100 - Ask 144.48 x 300 - Day's Range  141.97 - 152.84 - 52 Week Range  73.85 - 161.87 - Market Cap (intraday)  1.934T - Beta (5Y Monthly) -- - EPS (TTM)  -9.49 - Forward Dividend & Yield -- (0.00%)
- Fri 01 Jan | Yahoo Finance Singapore | Anthropic, PBC (ANT) stock price, news, quote and history
  https://sg.finance.yahoo.com/quote/ANT/
  > - Previous close  153.37 - Bid 141.38 x 100 - Ask 144.48 x 300 - Day's range  141.97 - 152.84 - 52-week range  73.85 - 161.87 - Market cap (intra-day)  1.934T - Beta (5Y monthly) -- - EPS (TTM)  -9.49 - Forward dividend & yield -- (0.00%)
- Wed 30 Dec | The Globe and Mail | ‘That Could Be Very Bad for Anthropic,’ Says Ed Yardeni. The Stock Has Soared 67% in a Month. Here’s the New Threat He Sees
  https://www.theglobeandmail.com/investing/markets/stocks/ANT/pressreleases/9479707/that-could-be-very-bad-for-anthropic-says-ed-yardeni-the-stock-has-soared-67-in-a-month-heres-the-new-threat-he-sees/
  > ‘That Could Be Very Bad for Anthropic,’ Says Ed Yardeni. The Stock Has Soared 67% in a Month. - Ed Yardeni warns NVIDIA's push into free open AI models to sell more chips could hurt Anthropic, even after its 67% monthly surge.
- Wed 30 Dec | AOL.com | ‘That Could Be Very Bad for Anthropic,’ Says Ed Yardeni. The Stock Has Soared 67% in a Month. Here’s the New Threat He Sees
  https://www.aol.com/articles/could-very-bad-anthropic-says-141750000.html
  > - Ed Yardeni warns NVIDIA's push into free open AI models to sell more chips could hurt Anthropic, even after its 67% monthly surge. - Anthropic spreads Claude across Amazon, Google and NVIDIA chips, so open models nearing the frontier test whether customers stay loyal.
## SYM -4.4%  Symbotic
- Fri 01 Jan | MoneyWeek | Symbotic has a wide moat and profit-making robots – should you invest?
  https://moneyweek.com/investments/tech-stocks/symbotic-has-a-wide-moat-and-profit-making-robots
- Thu 31 Dec | Traders Union | Symbotic stock falls nearly 5% as shares close well below key moving averages
  https://tradersunion.com/news/stocks/show/4925488-symbotic-slides-4-67percent-today/
- Thu 31 Dec | Yahoo Finance | Is Trending Stock Symbotic Inc. (SYM) a Buy Now?
  https://finance.yahoo.com/markets/stocks/articles/trending-stock-symbotic-inc-sym-130003218.html
- Thu 31 Dec | Seeking Alpha | Symbotic And Why The Walmart Dependency Doesn't Worry Me (NASDAQ:SYM)
  https://seekingalpha.com/article/4981261-symbotic-stock-why-walmart-dependency-doesnt-worry-me
## IONQ -4.2%  IonQ
- Fri 01 Jan | The Motley Fool | Should You Forget IonQ and Buy This Other Quantum Computing Stock Instead?
  https://www.fool.com/investing/2027/01/01/should-you-forget-ionq-and-buy-this-other-quantum-computing-stock-instead/
- Thu 31 Dec | Homeland411 | IonQ (NYSE: IONQ) Stock Price Prediction 2030: Can the Quantum Computing Firm Deliver?
  https://homeland411.com/ionq-nyse-ionq-stock-price-prediction-2030-can-the-quantum-computing-firm-deliver/
- Thu 31 Dec | Yahoo Finance | IonQ’s Index Inclusion Is Not Why I’m Bullish on the Stock
  https://finance.yahoo.com/markets/stocks/articles/ionq-index-inclusion-not-why-200718128.html
- Thu 31 Dec | 24/7 Wall St. | IonQ Is Down 4% Today but Up 24% in a Month Ahead of Its S&P MidCap Index Addition. What Will It Take to Get IONQ Stock Back to $40?
  https://247wallst.com/investing/2026/12/31/ionq-is-down-4-today-but-up-24-in-a-month-ahead-of-its-sp-midcap-index-addition-what-will-it-take-to-get-ionq-stock-back-to-40/
## UAL -4.2%  United Airlines Holdings
- Thu 31 Dec | GuruFocus | UAL Fairly Valued at $107.5: Is United Airlines a Buy?
  https://www.gurufocus.com/news/9277146/ual-fairly-valued-at-1075-is-united-airlines-a-buy
- Thu 31 Dec | GuruFocus | Is United Airlines Holdings (UAL) a Bargain After 4.2% Drop?
  https://www.gurufocus.com/news/9277105/is-united-airlines-holdings-ual-a-bargain-after-42-drop
- Thu 31 Dec | MarketWatch | United Airlines Holdings Inc. stock underperforms Thursday when compared to competitors
  https://www.marketwatch.com/data-news/united-airlines-holdings-inc-stock-underperforms-thursday-when-compared-to-competitors-70736d73-8d71630fbfbe
- Thu 31 Dec | Howl.Link | United Airlines (UAL) Heads Toward a $102 Support Test
  https://t.co/xPVBTLZGLh
```

## Results to record (results_due.py)
- No new results waiting: every desk stock that reported in the period is recorded.
- lastResults written but set_results.py not run, so the P/E is still on the old quarter: TMGH, PHDC, SWDY, FWRY, HRHO, JUFO, ALCN, MFPC, EAST, EFIH, AMOC, SKPC, EFID.
- Already recorded: COMI, ABUK, ETEL, ORAS, CLHO, EMFD, BQDC, EGAL.

## Coming up (seven days)
- 2027-01-06 JPM dividend
- 2027-01-08 ORCL dividend

## Views
- due 2026-12-31: Brent stays below $100 through December 31 (open)
- judged wrong with no lesson yet: The Nasdaq trails the Dow through December 31  <- write its `lesson`
- judged wrong with no lesson yet: Palm Hills eases to EGP 10.20–10.80 by end of December  <- write its `lesson`
    2026-12-31-egx30-above-48000: open -> on track
    2026-12-31-sp500-below-7600: open -> on track
    2026-12-05-nasdaq-lags-dow: open -> wrong  (Judged on its date: Nasdaq +1.3% against the Dow -2.4% since 2026-12-05.)
    2026-12-02-phdc-rates: open -> wrong  (Judged on its date: Palm Hills closed at 11.01 against the 10.20–10.80 range.)
    WARNING 2026-12-06-brent-below-100: due 2026-12-31 but its track cannot decide it: judge it by hand.

## Fair value
- Changed since the last run: SCEM +35% -> +39% (medium -> low); ADIB +32% -> +35% (medium -> high). Dropped out: MICH.
- Figures to check before trusting (a P/E under 3 or upside above 80%): ENGC (P/E 5.0, +125%), AMOC (P/E 4.2, +96%), MASR (P/E 4.6, +90%).
- Notes more than a month old: MASR, EXPA, MFPC, ORHD, EGAL, ABUK, COMI, PHDC, FWRY, ALCN, SWDY, EFIH, BTFH, CLHO, RMDA, JUFO, TMGH, ETEL, HRHO, CANA, MOIN, AMOC.
- In the ten cheapest or dearest with no note: ENGC, ORWE, EMFD, ARCC, ADIB, MTIE, PRDC, ZMID, MHOT, AMIA, ARAB.

## Due today
- Nothing beyond the daily steps.

## News leads by stock (stock_news.py; all leads for stocks that moved 2% or more, three for the rest)
News leads for the last 2 days, 2027-01-01. Open each story before using it.
## COMI  (8 leads)
- Thu 31 Dec | بوابة التكنولوجيا المالية | «البنك التجاري الدولي -مصر CIB» يقود ترتيب إصدار سندات توريق لصالح «درايف للتمويل» بقيمة 1.6 مليار جنيه
  https://fintechgate.net/261517
  > ضمن برنامج توريق بقيمة 25 مليار جنيه «البنك التجاري الدولي -مصر CIB» يقود ترتيب إصدار سندات توريق لصالح «درايف للتمويل» بقيمة 1.6 مليار جنيه
- Thu 31 Dec | بوابة المصرف | قطاع البنوك بالبورصة يُنهي الثلاثاء مرتفعًا.. وCIB وQNB وفيصل الإسلامي في صدارة المكاسب
  https://www.almasraf.news/قطاع-البنوك-بالبورصة-يُنهي-الثلاثاء-م/
  > سجل قطاع البنوك بالبورصة المصرية أداءً إيجابيًا خلال جلسة اليوم الثلاثاء، وفق بيانات متابعة الأسهم المنشورة، مع تباين واضح في تحركات الشركات المصرفية. وأظهرت بيانات السوق ارتفاعًا إجماليًا للقطاع بنحو 0.4%، مدعومًا بصعود عدد من الأسهم، في مقدمتها أسهم البنك التجاري الدولي وبنك قطر الوطني الأهلي وبنك فيصل الإسلامي بالجنيه.
- Thu 31 Dec | https://www.youlyou.com/ | البنك التجاري الدولي يستحوذ على 27.6% من شهادات الإيداع الأجنبية للأسهم المصرية
  https://www.youlyou.com/134950
  > استحوذ البنك التجاري الدولي مصر CIB على النصيب الأكبر من شهادات الإيداع الدولية المرتبطة بالأسهم المصرية، بنسبة بلغت 27.58% من إجمالي أسهم البنك وفقا لبيانات البورصة المصرية.
## ETEL  (8 leads)
- Thu 31 Dec | مستقبل وطن نيوز | المصرية للاتصالات تتيح استخدام تطبيقات 10 بنوك مجانًا أثناء التواجد خارج مصر في إجازة رأس السنة
  https://www.mwatan.news/1050093
  (page: did not load (403))
- Thu 31 Dec | جريدة البورصة | "المصرية للاتصالات" تتيح استخدام تطبيق بنك مصر من الخارج دون رسومٍ
  https://alborsaanews.com/2026/12/31/2017244
  > أعلنت الشركة المصرية إتاحة استخدام تطبيق BM Online التابع لبنك مصر لعملائها، والاستفادة من خدماته المصرفية الرقمية أثناء وجودهم خارج مصر، دون تحمل رسومٍ مقابل استهلاك بيانات الإنترنت الخاصة بالتطبيق، وذلك اعتبارًا من الخميس 31 ديسمبر 2026 ولمدةٍ محدودةٍ.
- Thu 31 Dec | اخبارك نت | المصرية للاتصالات تتيح استخدام تطبيق BM Online دون رسوم أثناء السفر بالخارج | أموال الغد
  https://akhbarak.net/news/details/49639260/4/المصرية-للاتصالات-تتيح-استخدام-تطبيق-bm-online-دون-رسوم-أثناء-السفر-بالخارج-أموال-الغد
  (same wording as the جريدة البورصة story above: one source, not two)
## PHDC  (1 leads)
- Thu 31 Dec | مباشر | بالم هيلز للتعمير ش م م (PHDC) - التقارير | مباشر
  https://www.mubasher.info/markets/EGX/stocks/PHDC/profile/reports
  (page: did not load (403))
## SWDY  (3 leads)
- Thu 31 Dec | energynews.pro | Elsewedy Electric KSA Trains Saudi Energy Teams on Cable Jointing Work
  https://energynews.pro/elsewedy-electric-ksa-trains-saudi-energy-teams-on-cable-jointing-work
  (page: only 0 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Thu 31 Dec | اخبارك نت | أفريكسيم بنك والسويدي للتكنولوجيا يدربان 145 شاباً أفريقياً خلال 2026 | أموال الغد
  http://akhbarak.net/news/details/49614627/4/أفريكسيم-بنك-والسويدي-للتكنولوجيا-يدربان-145-شابا-أفريقيا-خلال-2026-أموال-الغد
  > عززت أكاديمية البنك الأفريقي للتصدير والاستيراد «أفريكسيم بنك» وجامعة السويدي للتكنولوجيا وشركة السويدي إليكتريك شراكتها لتنمية مهارات الشباب الأفريقي وتأهيلهم لسوق العمل، بعدما أتاحت برامج التعاون المشترك فرص التدريب العملي وتنمية المهارات لنحو 145 شاباً وشابة خلال عام 2026، إلى جانب مشاركة 260 فريقاً من 15 دولة في البرنامج الأفريقي للابتكار في التكنولوجيا النظيفة.
- Wed 30 Dec | آراب فاينانس | السويدي إليكتريك تعرض إنشاء منطقة صناعية جديدة في غرب القاهرة
  https://www.arabfinance.com/ar/news/newdetails/مصر-توقع-7-اتفاقيات-كبرى-لإنتاج-الهيدروجين-الأخضر-بقيمة-40-مليار-دولار?id=601
  (page: only 13 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## FWRY  (4 leads)
- Thu 31 Dec | بوابة التكنولوجيا المالية | «إي فاينانس» و«حالا» و «فوري» تعزز حضور مصر في قائمة أكبر 10 شركات للتكنولوجيا المالية في أفريقيا ونيجيريا تستحوذ على أكثر 50%
  https://www.fintechgate.net/261530
  > 18 مليار دولار قيمة 10 من أكبر شركات التكنولوجيا المالية في أفريقيا خلال 2026 «إي فاينانس» و«حالا» و «فوري» تعزز حضور مصر في قائمة أكبر 10 شركات للتكنولوجيا المالية في أفريقيا ونيجيريا في الصدارة
- Thu 31 Dec | القاهرة 24 | الرقابة المالية توافق على نشر إفصاح «فوري» بشأن تخصيص 2.2% من أسهمها لنظام الإثابة والتحفيز
  https://www.cairo24.com/2557234
  > الرقابة المالية توافق على نشر إفصاح «فوري» بشأن تخصيص 2.2% من أسهمها لنظام الإثابة والتحفيز وافقت الهيئة العامة للرقابة المالية على نشر تقرير الإفصاح الخاص بشركة فوري لتكنولوجيا البنوك والمدفوعات الإلكترونية، بشأن إعادة تطبيق نظام الإثابة والتحفيز للعاملين والمديرين وأعضاء مجلس الإدارة التنفيذيين، على شاشات إعلانات البورصة المصرية. تفاصيل نظام الإثابة والتحفيز المقترح في فوري
- Thu 31 Dec | بوابة التكنولوجيا المالية | «فوري» المصرية تعتزم تخصيص 2.2% من أسهمها للعاملين وإتاحة شراء أسهم بخصم 50%
  https://www.fintechgate.net/261516
  > أسهم مجانية ضمن برنامج التحفيز «فوري» المصرية تعتزم تخصيص 2.2% من أسهمها للعاملين وإتاحة شراء أسهم بخصم 50%
## ABUK  (2 leads)
- Thu 31 Dec | بوابة المصرف | مؤتمر أبوقير للأسمدة
  https://www.almasraf.news/tag/مؤتمر-أبوقير-للأسمدة/
  (page: only 25 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Thu 31 Dec | اخبارك نت | البورصة توقف التداول على «موبكو» و«أبوقير للأسمدة» لحين ورود بيان من الشركتين | أموال الغد
  https://akhbarak.net/news/details/49584208/4/البورصة-توقف-التداول-على-موبكو-و-أبوقير-
  > قررت إدارة البورصة المصرية إيقاف التعامل على أسهم شركتي مصر لإنتاج الأسمدة «موبكو» وأبوقير للأسمدة والصناعات الكيماوية، اعتبارًا من بداية جلسة تداول اليوم الأربعاء 2 ديسمبر 2026، لحين ورود بيان من الشركتين.
## HRHO  (8 leads)
- Thu 31 Dec | شبكة رؤية الإخبارية | "إل في إم إتش" تعلن تسوية النزاع القانوني مع وريث هيرميس
  https://roayahnews.com/إل-في-إم-إتش-تعلن-تسوية-النزاع-القانون/
  (page: did not load (403))
- Thu 31 Dec | Forbes Middle East | مصطفى جاد رئيس قطاع الترويج وتغطية الاكتتاب في إي اف چي هيرميس: من زخم الطروحات إلى جودة الفرص
  https://www.forbesmiddleeast.com/ar/leadership/leaders-insights/moustafa-gad-head-of-ecm-at-efg-hermes-regional-capital-markets
  (page: only 0 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Thu 31 Dec | جريدة المال | إي إف جي هيرميس: نمو مبيعات سوق الدواء يتباطأ إلى %3 بنهاية 2026
  https://almalnews.com/2157543/إي-إف-جي-هيرميس-نمو-مبيعات-سوق/
  (page: only 67 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## JUFO  (4 leads)
- Fri 01 Jan | بوابة الوفد الإلكترونية | انقطاع مياه الشرب عن مدينة جهينة بسبب أعمال الصيانة
  https://www.alwafd.news/6037875
  (page: did not load (403))
- Fri 01 Jan | اليوم السابع | قطع مياه الشرب عن مدينة جهينة 24 ساعة بسبب أعمال صيانة بمحطة المياه.. اليوم
  https://www.youm7.com/story/2027/1/1/قطع-مياه-الشرب-عن-مدينة-جهينة-24-ساعة-بسبب-أعمال/7675144
  > أعلنت شركة مياه الشرب والصرف الصحي بسوهاج قطع مياه الشرب عن مدينة جهينة لمدة 24 ساعة، اعتبارا من الساعة التاسعة صباح اليوم الجمعة الموافق 1 يناير 2027، وحتى الساعة التاسعة صباح السبت الموافق 2 يناير 2027، وذلك بسبب توقف محطة المياه السطحية بمركز المراغة المغذية لمدينة جهينة، لتنفيذ أعمال الصيانة اللازمة بالمحطة.
- Thu 31 Dec | مبتدا | الأهرامات تتلألأ وأكتوبر تشتعل احتفالاً.. توافد في ميدان جهينة ووصلة دهشور لاستقبال العام الجديد (صور)
  https://www.mobtada.com/egypt/1683857/الأهرامات-تتلألأ-وأكتوبر-تشتعل-احتفالا-توافد-في-ميدان-جهينة-ووصلة-دهشور-لاستقبال-العام-الجديد-صور
  (page: did not load (403))
## ALCN  (1 leads)
- Thu 31 Dec | اخبارك نت | «الإسكندرية لتداول الحاويات» تستهدف تداول 1.12 مليون حاوية وتحقيق إيرادات 9.65 مليار جنيه خلال 2027 | أموال الغد
  http://akhbarak.net/news/details/49633752/4/الإسكندرية-لتداول-الحاويات-تستهدف-تداول-1-12-مليون-حاوية-وتحقيق-إيرادات-9-65-مليار-جنيه-خلال-2027-أموال-الغد
  > اعتمد مجلس إدارة شركة «الإسكندرية لتداول الحاويات والبضائع» الموازنة التقديرية للشركة عن عام 2027، مستهدفًا تداول نحو 1.12 مليون حاوية مكافئة، وتحقيق إيرادات نشاط جارٍ بقيمة 9.65 مليار جنيه.
## MFPC  (2 leads)
- Thu 31 Dec | اخبارك نت | البورصة توقف التداول على «موبكو» و«أبوقير للأسمدة» لحين ورود بيان من الشركتين | أموال الغد
  https://akhbarak.net/news/details/49584208/4/البورصة-توقف-التداول-على-موبكو-و-أبوقير-
  > قررت إدارة البورصة المصرية إيقاف التعامل على أسهم شركتي مصر لإنتاج الأسمدة «موبكو» وأبوقير للأسمدة والصناعات الكيماوية، اعتبارًا من بداية جلسة تداول اليوم الأربعاء 2 ديسمبر 2026، لحين ورود بيان من الشركتين.
- Wed 30 Dec | أموال الغد | النعيم: عدالة تقييم المساهمين واختلاف تسعير الغاز يحسمان شروط اندماج «أبوقير» و«موبكو»
  https://amwalalghad.com/2026/12/30/النعيم-عدالة-تقييم-المساهمين-واختلاف/
  > رأت نوران أحمد، محلل قطاعي السلع الاستهلاكية والأسمدة بشركة النعيم، أن مقترح الحكومة دمج شركتي أبوقير للأسمدة (ABUK) ومصر لإنتاج الأسمدة – موبكو (MFPC) قد يفضي إلى إنشاء منصة متكاملة أكبر حجمًا، تجمع أكبر شركتين مدرجتين لإنتاج الأسمدة النيتروجينية في مصر، وتتمتع بطاقة إنتاجية مرتفعة وقدرات تصديرية أوسع وأهمية استراتيجية للقطاعين الصناعي والتصديري. [Figures on the page: consolidated; nine months. Check which one each figure is.]
## EAST  (5 leads)
- Thu 31 Dec | بوابة الزهراء الإخبارية | الزمالك يودع بطولة كأس مصر عقب هزيمته المفاجئة أمام فريق الشرقية للدخان إنبي
  https://www.zahraa.mr/115276/الزمالك-يودع-بطولة-كأس-مصر-عقب-هزيمته-ا/
  (page read: it never names the company, so probably not about it: skip)
- Thu 31 Dec | بوابة الزهراء الإخبارية | تعادل سلبي يخيم على مواجهة الزمالك وفريق الشرقية للدخان ضمن منافسات كأس مصر
  https://www.zahraa.mr/115238/تعادل-سلبي-يخيم-على-مواجهة-الزمالك-وفر/
  (page read: it never names the company, so probably not about it: skip)
- Thu 31 Dec | بوابة الزهراء الإخبارية | شاهد البث المباشر لمواجهة الزمالك وفريق الشرقية للدخان في منافسات كأس مصر لكرة القدم
  https://www.zahraa.mr/115074/شاهد-البث-المباشر-لمواجهة-الزمالك-وفر/
  (page read: it never names the company, so probably not about it: skip)
## EFIH  (5 leads)
- Thu 31 Dec | بوابة التكنولوجيا المالية | «إي فاينانس» و«حالا» و «فوري» تعزز حضور مصر في قائمة أكبر 10 شركات للتكنولوجيا المالية في أفريقيا ونيجيريا تستحوذ على أكثر 50%
  https://www.fintechgate.net/261530
  > 18 مليار دولار قيمة 10 من أكبر شركات التكنولوجيا المالية في أفريقيا خلال 2026 «إي فاينانس» و«حالا» و «فوري» تعزز حضور مصر في قائمة أكبر 10 شركات للتكنولوجيا المالية في أفريقيا ونيجيريا في الصدارة
- Thu 31 Dec | القاهرة 24 | الرقابة المالية توافق على نشر إفصاح إي فاينانس بشأن تخصيص 258 مليون سهم لنظام إثابة العاملين
  https://www.cairo24.com/2557224
  > الرقابة المالية توافق على نشر إفصاح إي فاينانس بشأن تخصيص 258 مليون سهم لنظام إثابة العاملين وافقت الهيئة العامة للرقابة المالية على نشر تقرير إفصاح شركة إي فاينانس للاستثمارات المالية والرقمية وشركاتها التابعة، بشأن نظام الإثابة والتحفيز المقترح للعاملين، على شاشات إعلانات البورصة المصرية، وذلك وفقًا لأحكام المادة 50 من قواعد قيد وشطب الأوراق المالية.
- Thu 31 Dec | جريدة البورصة | «إي فاينانس» تقر زيادة رأسمالها 3% عبر نظام إثابة وتحفيز العاملين
  https://alborsaanews.com/2026/12/31/2017274
  > وافقت شركة إي فاينانس للاستثمارات المالية والرقمية على تطبيق نظام للإثابة والتحفيز من خلال الوعد ببيع أسهم الشركة بأسعار ميسرة للعاملين وأعضاء مجلس الإدارة التنفيذيين والمديرين والموظفين بالشركة وشركاتها التابعة، بما يتضمن زيادة رأسمال الشركة بنسبة 3%.
## BQDC  (8 leads)
- Thu 31 Dec | بنكي | بنك القاهرة يوضح كيفية استخدام الموبايل البنكي
  https://www.bankygate.com/204807
  > أعلن بنك القاهرة اليوم الخميس الموافق 31 ديسمبر عبر صفحته الرسمية على موقع التواصل الإجتماعي “فيسبوك”عن ضرورة اتخاذ عدد من الإجراءات لضمان استمرار استخدام العملاء لخدماته المصرفية الإلكترونية بأمان أثناء تواجدهم خارج مصر، وفي مقدمتها التأكد من تفعيل خدمة التجوال الدولي على شريحة الاتصال المصرية، حتى يتمكنوا من الاستفادة من خدمتي الإنترنت البنكي والموبايل البنكي ...
- Thu 31 Dec | الحق والضلال | عائد يصل إلى 18.50%.. بنك القاهرة يعلن أسعار الفائدة الجديدة على حساب ثروة
  https://www.christian-dogma.com/2309883
  > عائد يصل إلى 18.50%.. بنك القاهرة يعلن أسعار الفائدة الجديدة على حساب ثروة أعلن بنك القاهرة رفع سعر العائد السنوي على حساب التوفير «ثروة» ليصل إلى 18.50%، مع صرف الأرباح بشكل شهري، واحتساب العائد وفق رصيد إقفال الحساب اليومي، في إطار إتاحة عوائد متفاوتة تتناسب مع قيمة المدخرات المودعة بالحساب.
- Thu 31 Dec | بوابة المصرف | البنك المركزي المصري Banque du Caire
  https://www.almasraf.news/tag/البنك-المركزي-المصري-banque-du-caire/
  (page: only 22 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## AMOC  (5 leads)
- Wed 30 Dec | المصري اليوم | «أموك» تستهدف 2.554 مليار جنيه أرباحًا خلال 2027
  https://www.almasryalyoum.com/news/details/4453267
  > «أموك» تستهدف 2.554 مليار جنيه أرباحًا خلال 2027 وافق مجلس إدارة شركة الإسكندرية للزيوت المعدنية «أموك»، على الموازنة التخطيطية الجارية المقترحة للعام المالى 2027، والتى تستهدف تحقيق صافى ربح بعد الضريبة بقيمة 2.554 مليار جنيه، بزيادة نسبتها 22٪ مقارنةً بمستهدف العام المالى 2026 البالغ 2.099 مليار جنيه، وذلك بعد عرضها على لجنة المراجعة والحوكمة.
- Wed 30 Dec | Howl.Link | بأرباح مستهدفة 2.55 مليار جنيه.. "أموك" تكشف عن خطتها المالية لعام 2027 - إيجي إن
  https://t.co/2A9VVfguXn
  (page: only 0 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Wed 30 Dec | Egypt Oil & Gas | AMOC Allocates EGP 788 Mn for Capital Investments in FY2026/27
  https://egyptoil-gas.com/news/amoc-allocates-egp-788-mn-for-capital-investments-in-fy2026-27/
  > Alexandria Mineral Oils Company (AMOC) has approved a capital budget of approximately EGP 788 million for fiscal year (FY) 2026/2027, while projecting a 22% increase in net profit after tax to EGP 2.55 billion, according to a disclosure sent to the Egyptian Exchange(EGX).
## EFID  (1 leads)
- Thu 31 Dec | Trendtype | Edita signs toll manufacturing deal with Future Foods to expand rusks capacity
  https://trendtype.com/insights/edita-signs-toll-manufacturing-deal-with-future-foods-to-expand-rusks-capacity/
  > Edita signs toll manufacturing deal with Future Foods to expand rusks capacity Egypt's Edita Food Industries has signed a toll manufacturing agreement with Future Foods on 22nd December 2026 for Food Industries to produce salty snacks under its rusks segment.
## AAPL  (8 leads)
- Fri 01 Jan | 조선일보 | Memory Wins Despite Halved Stock Prices as Nvidia Falls and Apple Rises
  https://www.chosun.com/english/industry-en/2027/01/01/AO7FM44F7ZHNTPAEZAMKH5URDY/
  (page: only 0 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Fri 01 Jan | TradingView | Did Apple's stock split make shareholders richer for NASDAQ:AAPL by chanceuponatrade
  https://www.tradingview.com/chart/AAPL/QpL4egP7-Did-Apple-s-stock-split-make-shareholders-richer/
  > On Friday 28 August 2020 one Apple share cost 499.23 US dollars. On the next trading day the same company was split into four times as many shares. - Before: 1 share at 499.23. - After: 4 shares, each worth 124.81. - Total before and after: about 499.
- Thu 31 Dec | 9to5Mac | Apple stock closes 2026 up 24%, continues longest positive streak since 2014
  https://news.google.com/rss/articles/CBMiqgFBVV95cUxQazRacE02VU02XzRPekx5U2V4SWpUV2wxZGR0Ukh5RFpzTDdnNHdhaFBrVTVQaFZ0ZDZqZGRibFBqN1VOOWE1TG5YdmZ2bXd3c1paU1NLbFJ2aWcxMWJnb0FXU3V3NGJHZjloc0pQM3BJeXh3LUNNNmJVRk42Wk90VUV2WkZEemEzV1p
  > In a year marked by AI-related headwinds, component shortages, a CEO transition, and regulatory uncertainty, Apple closed 2026 as the best-performing company among its peers. Here are the details. Apple stock sees fourth consecutive year of gains
## MSFT  (8 leads)
- Fri 01 Jan | Simply Wall St | 3 AI Infrastructure Stocks Investors Should Know Beyond Microsoft And Alphabet
  https://simplywall.st/stocks/us/semiconductors/nasdaq-crdo/credo-technology-group-holding/news/3-ai-infrastructure-stocks-investors-should-know-beyond-micr
  > AI infrastructure and cloud platforms are pulling huge attention as investors weigh upbeat 2027 growth forecasts against stubbornly tight central bank policy and wide disagreement on where the S&P 500 might end up. High AI spending, slower but still heavy, creates both excitement and fear of a sharp tech correction.
- Fri 01 Jan | Yahoo Finance | Microsoft Stock And Other Cash Rich Tech Names For Higher Rates
  https://finance.yahoo.com/markets/stocks/articles/microsoft-stock-other-cash-rich-081100703.html
  (page read: it never names the company, so probably not about it: skip)
- Fri 01 Jan | Blockchain News | Microsoft (MSFT) Stock Price Prediction: $457.77 holds above support as analysts keep a $635.32 target in view
  https://blockchain.news/news/20270101-price-prediction-target-msft-45777-holds-above-support-as-analysts
  > Price action: a shallow pullback, not a breakdown Microsoft (MSFT) is changing hands at $457.77 after a 0.78% daily decline, with the session range stretching from $463.30 to $453.68. That keeps the stock close to the $458.25 pivot and above the $453.20 immediate support, while the stronger floor sits lower at $448.63.
## NVDA  (8 leads)
- Fri 01 Jan | Trefis | Nvidia Or Anthropic? Being Right Can Still Cost You
  https://www.trefis.com/stock/nvda/articles/638798/nvidia-or-anthropic-being-right-can-still-cost-you/2027-01-01
  > Being Right Can Still Cost You You believe in AI and want shares of Nvidia or Claude’s maker, Anthropic. In 2000, people believed in the internet and bought Cisco at its peak. More than 12 years later, their shares were still down 80%. Nvidia makes the chips most AI runs on.
- Fri 01 Jan | TradingView | NVDA: Nvidia Sheds $2.5 Trillion in Market Value from Its Peak. Can the AI Giant Rebuild?
  https://www.tradingview.com/news/tradingview:236f9f82c094b:0-nvda-nvidia-sheds-2-5-trillion-in-market-value-from-its-peak-can-the-ai-giant-rebuild/
  > NVDA: Nvidia Sheds $2.5 Trillion in Market Value from Its Peak. Can the AI Giant Rebuild? - Nvidia stock drops 27.7% in 2026 - Market value falls from $5.8T to $3.2T - Revenue could exceed $700B next fiscal year World's most prominent AI chipmaker just recorded its worst year since 2022.
- Fri 01 Jan | Buttondown | Thursday, December 31, 2026: Nvidia Stock Falls 27% in 2026 as Megaspeed Probe Lingers
  https://buttondown.com/pomegra/archive/daily-briefing-2026-12-31/
  > Thursday, December 31, 2026: Nvidia Stock Falls 27% in 2026 as Megaspeed Probe Lingers Nvidia Stock Falls 27% in 2026 as Megaspeed Probe Lingers Nvidia (NVDA) closed 2026 near $135.79, down 27%, as the Megaspeed chip-diversion cases and governance questions keep weighing on the AI stocks leader.
## AMZN  (8 leads)
- Fri 01 Jan | The Motley Fool | The Next Amazon Is Already Here in 2027. And It’s Trading for a Massive Discount
  https://www.fool.com/investing/2027/01/01/the-next-amazon-is-already-here-in-2027-and-it-s-trading-for-a-massive-discount/
  > By Anand Chokkavelu – - • MercadoLibre’s trailing revenue is $38.5 billion. Amazon’s 2010 revenue was $34.2 billion. Both grew about 40% that year while plowing profits back into logistics. - • The stock is down over 40% from its January high and trades at about 1.9 times sales, less than half its five-year average.
- Fri 01 Jan | Stocktwits | T, AMZN Stocks In Focus — AT&T, Amazon Leo Partner To Expand Satellite Broadband For Businesses
  https://stocktwits.com/news-articles/markets/equity/t-amzn-stocks-in-focus-at-and-t-amazon-leo-partner-to-expand-satellite-broadband-for-businesses/cZtE2toRJUv
  > AT&T (T) is partnering with Amazon.com (AMZN) to bring satellite internet to business customers, combining Amazon Leo’s low-Earth-orbit satellite services with AT&T’s fiber and 5G networks. The deal expands AT&T Business’ connectivity offering as Amazon works to establish its satellite network and compete in a market dominated by SpaceX’s (SPCX) Starlink.
- Fri 01 Jan | Investing.com | Cathie Wood’s ARK sells Amazon stock, buys Bullish and Coinbase
  https://www.investing.com/news/company-news/cathie-woods-ark-sells-amazon-stock-buys-bullish-and-coinbase-93CH-5109606
  (page: did not load (403))
## GOOGL  (8 leads)
- Fri 01 Jan | TradingKey | Alphabet Stock After the Gemini Breach: Will GOOGL Retest $259.11?
  https://www.tradingkey.com/analysis/stocks/us-stocks/262365907-alphabet-stock-after-gemini-breach-googl-retest-259-11-support-296-78-pivot-8-k-model-weights-triangle-january-1-2027-tradingkey
  > Alphabet Stock After the Gemini Breach: Will GOOGL Retest $259.11? Alphabet shares fell 2.8% following the SEC disclosure of a cybersecurity incident involving unauthorized access to a cloud testing environment and code copying from two Gemini AI models.
- Fri 01 Jan | The Motley Fool | Alphabet Took Verizon's Place in the Dow in June. Here's Which Stock I Like Better for 2027.
  https://www.fool.com/investing/2027/01/01/alphabet-took-verizon-s-place-in-the-dow-in-june-here-s-which-stock-i-like-better-for-2027/
  > By Daniel Sparks – - Google Cloud's revenue more than doubled year over year in Alphabet's most recently reported quarter. - Verizon generated more free cash flow than Alphabet over the past four reported quarters. [Figures on the page: nine months; one quarter. Check which one each figure is.]
- Thu 31 Dec | Fox Business | Barron's stock picks for 2027: Panelists break down Alphabet, Ibex and more
  https://www.foxbusiness.com/video/6410368311112
  (page read: it never names the company, so probably not about it: skip)
## META  (8 leads)
- Fri 01 Jan | The Motley Fool | OpenAI, Anthropic, and Meta Just Went All In on Voice AI. Here's What That Means for SoundHound AI in 2027.
  https://www.fool.com/investing/2027/01/01/openai-anthropic-and-meta-just-went-all-in-on-voice-ai-here-s-what-that-means-for-soundhound-ai-in-2027/
  > By John Bromels – - OpenAI, Anthropic, and Meta Platforms all rolled out new AI voice tools in December. - OpenAI and Meta now sell the building blocks for phone agents, and SoundHound's customer service business is hitting the skids.
- Fri 01 Jan | AD HOC NEWS | Bank Leumi stock seeks Supreme Court appeal over Meta scam ads
  https://www.ad-hoc-news.de/boerse/news/corporate-news/bank-leumi-stock-seeks-supreme-court-appeal-over-meta-scam-ads/70716316
  > Bank Leumi filed an application for permission to appeal to Israel's Supreme Court on December 31, 2026, after the Tel Aviv District Court rejected an interim order against Meta. The legal move concerns sponsored advertisements on Facebook and Instagram that allegedly impersonate the bank.
- Fri 01 Jan | Blockchain News | Meta Platforms (META) Stock Price Prediction: $705.28 Holds Above Pivot as Bulls Test $710-$715 Resistance
  https://blockchain.news/news/20270101-price-prediction-meta-70528-holds-above-pivot-as-bulls
  > Price action: constructive, but still boxed in Meta Platforms (META) is trading at $705.28, up 0.63% over the last 24 hours, after moving inside a tight $707.25 to $694.49 range. That keeps META above its $702.34 pivot, but still below immediate resistance at $710.19 and the stronger $715.10 ceiling.
## TSLA  (8 leads)
- Fri 01 Jan | The Motley Fool | Is a $29,990 Cybercab a Better Investment Than $29,990 of Tesla Stock?
  https://www.fool.com/investing/2027/01/01/is-a-29990-cybercab-a-better-investment-than-29990-of-tesla-stock/
  > By Jeff Siegel – - Cybercab ownership could provide an alternative to owning Tesla stock. - Tesla could generate billions in recurring subscription revenue. - Tesla shareholders could benefit without assuming vehicle ownership risks.
- Fri 01 Jan | Yahoo Finance | China just handed Tesla a battery problem
  https://finance.yahoo.com/energy/articles/china-just-handed-tesla-battery-040700122.html
  > When a product becomes a commodity, nobody pays extra for the name on the box. The sale goes to whoever can shave a little more off the price. The average lithium-ion pack costs 92% less than it did in 2010, according to ESS News, which cited BloombergNEF's annual price survey on Dec.
- Fri 01 Jan | Investing.com | Cathie Wood’s ARK sells Tesla stock amid ongoing divestment
  https://www.investing.com/news/company-news/cathie-woods-ark-sells-tesla-stock-amid-ongoing-divestment-93CH-5109301
  (page: did not load (403))
## JPM  (8 leads)
- Fri 01 Jan | Yahoo! Finance Canada | JPMorgan U.S. Analyst ETF (JUSE) Stock Forum & Discussion - Yahoo Finance
  https://ca.finance.yahoo.com/quote/JUSE/community/
  (page: did not load (404))
- Fri 01 Jan | Livemint | Stock market 2027 predictions, outlook: Nifty, Sensex forecast by Jefferies, Nomura, JPMorgan, Macquarie, ICICI Direct
  https://www.livemint.com/market/stock-market-news/stock-market-2027-predictions-outlook-nifty-sensex-forecast-by-jefferies-nomura-jpmorgan-macquarie-icici-direct-11798771176066.html
  > Stock market 2027 predictions: Indian stock market indices, Sensex and Nifty 50 closed the last trading session of 2026 (December 31) nearly 1% higher. Despite the strong finish, both Sensex and Nifty recorded their first annual decline in 11 years, falling over 3% in 2026.
- Fri 01 Jan | Stocktwits | GOOGL Stock Rises After Gemini 4 Argon Launch, But JPMorgan Says Google Must Reclaim AI Leadership
  https://stocktwits.com/news-articles/markets/equity/googl-stock-gemini-4-argon-launch-reclaim-leadership/cZD05VWRBip
  > Alphabet (GOOG, GOOGL) shares rose Thursday after Google unveiled Gemini 4 Argon, its latest frontier AI model, with JPMorgan saying the launch could help the company re-establish itself at the front of the AI race.
## XOM  (8 leads)
- Fri 01 Jan | Punch Newspapers | ExxonMobil eyes over 70,000bpd from Nigeria’s Usan oilfield
  https://punchng.com/exxonmobil-eyes-over-70000bpd-from-nigerias-usan-oilfield/?utm_source=rss.punchng.com&utm_medium=web
  > ExxonMobil is targeting crude oil production of more than 70,000 barrels per day from Nigeria’s Usan deepwater field in 2027 following the completion of three wells under its ongoing seven-well drilling programme.
- Fri 01 Jan | AFP.com | SLB OneSubsea Awarded Sixth Consecutive Umbilical Contract by ExxonMobil Guyana Limited
  https://www.afp.com/es/node/3858042
  (page: did not load (403))
- Fri 01 Jan | TheCable | ExxonMobil to raise Usan oil production above 70,000bpd in 2027
  https://www.thecable.ng/exxonmobil-to-raise-usan-oil-production-above-70000bpd-in-2027/
  > ExxonMobil says it plans to increase oil production at the Usan deepwater field to over 70,000 barrels per day (bpd) in 2027. On July 9, ExxonMobil and its partners committed $1 billion to the on-block activities for the infill project in oil mining lease (OML) 138.
## AVGO  (8 leads)
- Fri 01 Jan | The Motley Fool | President Trump's Portfolio Sells Broadcom Stock and Buys an AI Stock That Could Soar More Than 60%
  https://www.fool.com/investing/2027/01/01/president-trump-sells-broadcom-stock-buy-ai-stock-soar-60/
  > By Trevor Jennewine – - President Trump’s latest financial disclosure shows his investment accounts sold Broadcom and purchased Nvidia in September. - Nvidia is the market leader in AI accelerators, and the company reported 103% revenue growth in the most recent quarter.
- Fri 01 Jan | Univest | AI Stocks 2026: Nvidia, Broadcom, Micron Gains and Losses
  https://univest.in/blogs/ai-stocks-2026-scorecard-nvidia-broadcom-micron-biggest-gains-losses-wall-street-year-end-nifty-it-1-january-2027
  > AI Stocks 2026 Scorecard: Micron Adds US$538 Billion, Nvidia Sheds US$1,128 Billion and What the Split Means for Indian IT Investors Updated: 1 Jan 2027 • 8:56 am The AI stocks 2026 scorecard shows that the market rewarded companies that sell chips, memory and security to AI builders more than the builders themselves.
- Fri 01 Jan | Livemint | US markets today: Nvidia, Broadcom to Anthropic – Which AI stocks ended 2026 with biggest gains and losses?
  https://www.livemint.com/market/stock-market-news/us-markets-today-nvidia-broadcom-to-anthropic-which-ai-stocks-ended-2026-with-biggest-gains-and-losses-11798769272104.html
  > US markets today: US AI stocks ended the final trading session of 2026 on a mixed note on Thursday, December 31, as investors assessed the outlook for artificial intelligence (AI) spending, semiconductor demand and valuations. Nvidia shares fell 1.33% to close at $134.85, while Advanced Micro Devices (AMD) declined 1.41% to $466.37.
## BRK.B  (8 leads)
- Fri 01 Jan | Startup Fortune | Berkshire Beat the S&P 500 by Nearly 11 Points in Greg Abel's First Year
  https://startupfortune.com/berkshire-beat-the-sp-500-by-nearly-11-points-in-greg-abels-first-year/
  > One strong quarter can make a whole year look brilliant. Before you treat Berkshire as your shelter for 2027, you should know when its lead showed up and what Greg Abel did to earn it. Yes, Berkshire Hathaway beat the S&P 500 in 2026, and it wasn't close. [Figures on the page: nine months; one quarter. Check which one each figure is.]
- Fri 01 Jan | Yahoo Finance | Berkshire Hathaway (BRK.A) Stock Trades At A Discount To Fair Value
  https://finance.yahoo.com/markets/stocks/articles/berkshire-hathaway-brk-stock-trades-020857236.html
  > Berkshire Hathaway has delivered a strong run over the past few years, and the stock's recent climb leaves investors asking how firmly that performance is backed by the returns the conglomerate earns on its capital.
- Fri 01 Jan | AFP.com | Investing legend Warren Buffett dead at 96
  https://www.afp.com/de/node/3855737
  (page: did not load (403))
## WMT  (8 leads)
- Fri 01 Jan | Investing.com Nigeria | Walmart executive sells $142,600 in company shares By Investing.com
  https://ng.investing.com/news/stock-market-news/walmart-executive-sells-142600-in-company-shares-93CH-2881085
  (page: did not load (403))
- Fri 01 Jan | StockTitan | Walmart Executive VP Dallaire Reports Trust Share Sale
  https://www.stocktitan.net/sec-filings/WMT/form-4-walmart-inc-insider-trading-activity-b2cd3839b12b.html
  > Walmart Executive VP Dallaire Reports Trust Share Sale How this Sentiment score works Rules score the purchases and sales in this filing on a scale of 1 to 5, by which side is larger and by how much.
- Thu 31 Dec | MarketWatch | The most popular Moneyist column of 2026 came from a man in his 70s working at Walmart
  https://www.marketwatch.com/story/the-most-popular-moneyist-column-of-2026-came-from-a-man-in-his-70s-working-at-walmart-f471edcb
  (page: did not load (401))
## V  (8 leads)
- Fri 01 Jan | JournalArta | Visa stock fell 1.85% as the S&P 500 lost 0.9%
  https://journalarta.com/en/2027/01/01/visa-shares-fell-1-85-as-the-sp-500-slipped-0-9-despite-a-stronger-month-for-the-payments-processor/
  > Visa shares fell 1.85% as the S&P 500 slipped 0.9%, despite a stronger month for the payments processor 31 down 1.85%, outpacing losses across major US indexes. Visa shares fell 1.85% on Dec. 31, outpacing a 0.9% decline in the S&P 500 ahead of the payments processor’s next earnings disclosure.
- Thu 31 Dec | MarketBeat | Visa (NYSE:V) Stock Price Down 1.9% - Here's Why
  https://www.marketbeat.com/instant-alerts/price-visa-nyse-v-stock-price-down-19-heres-why-2026-12-31/
  (page: did not load (403))
- Thu 31 Dec | JournalArta | GreensKeeper Flags Visa Stablecoin Push as Stock Gains 23.5%
  https://journalarta.com/en/2027/01/01/greenskeeper-asset-management-says-visa-stablecoin-platform-targets-cross-border-settlement-threats/
  > GreensKeeper Asset Management Says Visa Stablecoin Platform Targets Cross-Border Settlement Threats launched the Visa Stablecoin Platform in Q3 2026 as a founding partner in the Open USD ecosystem, while shares closed at $443.11 on December 30.
- Thu 31 Dec | Crypto Briefing | TRON DAO says Visa dashboard shows $6.31 trillion in USDT volume on TRON
  https://cryptobriefing.com/tron-usdt-volume-visa-dashboard/
  > Visa's onchain analytics data, as highlighted by TRON DAO, puts TRON's cumulative USDT activity far ahead of Ethereum's comparable figure. More USDT keeps moving over TRON. TRON DAO says Visa’s Onchain Analytics Dashboard now shows $6.31 trillion in cumulative USDT transaction volume on the TRON network. Allium Labs powers Visa’s dashboard.
- Thu 31 Dec | 재경일보 | Visa Inc. Closes Lower at $439.86 Amidst Broader Market Uncertainties
  https://news.jkn.co.kr/editions/english/post/1217596
- Thu 31 Dec | Yahoo Finance | Visa (V) Unveils Stablecoin Platform to Co-Opt Emerging Cross-Border Payment Rails
  https://finance.yahoo.com/markets/stocks/articles/visa-v-unveils-stablecoin-platform-170126381.html
- Thu 31 Dec | Benzinga | How Visa Stacks Up Against Mastercard Incorporated And PayPal
  https://www.benzinga.com/news/26/12/64533644/how-visa-stacks-up-against-mastercard-incorporated-and-paypal
- Thu 31 Dec | Kalkine Media | Visa (NYSE:V) Builds Momentum With New Digital Payments Initiatives
  https://kalkinemedia.com/us/stocks/financial/visa-nysev-builds-momentum-with-new-digital-payments-initiatives
## ORCL  (8 leads)
- Fri 01 Jan | TOKENPOST | Oracle Shares Close at $110.91 After Falling 1.97% on Dec. 31
  https://www.tokenpost.com/news/investing/85038
  > Oracle (ORCL) shares closed at $110.91 on Dec. 31 after falling 1.97%, ending the session just above their 50-day average as positioning in Binance contracts linked to the stock leaned long. The shares traded between $109.71 and $113.99 during the session.
- Fri 01 Jan | Blockchain News | Oracle (ORCL) Stock Price Prediction: Shares test $111 as analyst targets cluster far above spot
  https://blockchain.news/news/20270101-price-prediction-orcl-shares-test-111-as-analyst-targets
  > Price action: $111 is the line the market is defending Oracle (ORCL) finished the session at $110.91, down 1.97% on the day and inside a $109.71 to $113.99 intraday range.
- Thu 31 Dec | TIKR.com | Broadcom Reportedly Agrees to Lend Oracle Up to $15.7 Billion for OpenAI’s Jalapeño Chips. Cerebras Is the Real Loser
  https://www.tikr.com/blog/broadcom-reportedly-agrees-to-lend-oracle-up-to-15-7-billion-for-openais-jalapeno-chips-cerebras-is-the-real-loser?ref=tikrblog
  > - Broadcom (AVGO) reportedly agreed to provide Oracle (ORCL) with up to $15.7 billion in secured financing for OpenAI’s Jalapeño chips. - Cerebras Systems (CBRS) generated 34% of its third-quarter GAAP revenue from OpenAI, which also accounts for a substantial portion of its $26.1 billion backlog. [Figures on the page: nine months; one quarter. Check which one each figure is.]
- Thu 31 Dec | Blockonomi | Broadcom Inc. (AVGO) Stock: $15.7B Oracle AI Chip Loan Raises Credit Risks
  https://blockonomi.com/broadcom-inc-avgo-stock-15-7b-oracle-ai-chip-loan-raises-credit-risks/
  > - Broadcom stock falls 1.74% to $386.85 as Oracle financing raises credit risks. - Broadcom reportedly offers Oracle a $15.7 billion loan at a fixed 5.5% rate. - Oracle’s debt reaches $187.85 billion as demand for AI infrastructure grows. - Broadcom’s loan commitment represents 34.7% of its fiscal 2026 free cash flow.
- Thu 31 Dec | MarketBeat | Oracle (NYSE:ORCL) Stock Falls 2.3% - Should You Sell?
  https://www.marketbeat.com/instant-alerts/price-oracle-nyse-orcl-stock-falls-23-should-you-sell-2026-12-31/
- Thu 31 Dec | Pluang | A reported Oracle facility of up to $15.7 billi...
  https://pluang.com/en/news-feed/kesepakatan-oracle-broadcom-15-7-miliar-chip-kustom
- Thu 31 Dec | The Globe and Mail | Broadcom’s Reported $15.7B Oracle Deal Locks Out Nvidia—Buy the Custom Silicon Breakout
  https://www.theglobeandmail.com/investing/markets/stocks/ORCL/pressreleases/9497346/broadcoms-reported-157b-oracle-deal-locks-out-nvidiabuy-the-custom-silicon-breakout/
- Thu 31 Dec | Simply Wall St | Oracle (ORCL), Why Is It Back In The Spotlight?
  https://simplywall.st/stocks/us/software/nyse-orcl/oracle/news/oracle-orcl-why-is-it-back-in-the-spotlight
## COST  (8 leads)
- Fri 01 Jan | NewsBreak: Local News & Alerts | What’s open on Christmas Eve 2026? UPS, Costco, banks, mail delivery, stock markets, restaurants
  https://www.newsbreak.com/nj-com-513172/5087048389229-what-s-open-on-christmas-eve-2026-ups-costco-banks-mail-delivery-stock-markets-restaurants
  > NJ.com is New Jersey's largest website for local news, sports, entertainment, jobs, autos, real estate and information, affiliated with 12 New Jersey newspapers. No matter what part of the state you hail from, you can find news on NJ.com from your town. What’s open on Christmas Eve 2026?
- Thu 31 Dec | Yahoo | What’s open on New Year’s Day 2027? Costco, USPS, banks, mail delivery, stock markets, restaurants, more
  https://www.yahoo.com/lifestyle/food-drink/articles/open-day-2027-costco-usps-210356767.html
  (page read: it never names the company, so probably not about it: skip)
- Thu 31 Dec | BroBible | Texas Man Credits Costco Pizza With Growing His Bank Account To 6 Figures
  https://brobible.com/culture/article/texas-costco-pizza-6-figures/
  > Apparently, the secret to growing your bank account could be hiding in the Costco food court. While financial gurus might encourage you to stop buying your morning Starbucks or cut back on avocado toast, one Texas man is crediting his financial success, in part, to a reliable $10 pizza.
## NFLX  (8 leads)
- Fri 01 Jan | Foreign Policy Journal | Netflix (NASDAQ: NFLX) Shares Sink 31% In 2026 Even As Christmas NFL Broadcast Shatters Decades-Old Viewership Mark
  https://www.foreignpolicyjournal.com/2026/12/31/netflix-nasdaq-nflx-shares-sink-31-in-2026-even-as-christmas-nfl-broadcast-shatters-decades-old-viewership-mark/
  > A brutal year for Netflix (NASDAQ: NFLX) investors has not been softened by a blockbuster sports broadcasting performance that broke a record standing since 1989. The streaming giant’s stock has shed 31% through the final days of 2026, weighed down by mounting anxiety over slowing user engagement across its platform.
- Fri 01 Jan | The Hollywood Reporter | ‘Real Housewives’ Star Wendy Osefo’s Husband Says Netflix Should Make a Movie About Their “Story” After Legal Battle
  https://www.hollywoodreporter.com/movies/movie-news/real-housewives-wendy-osefo-husband-netflix-movie-legal-battle-1236788022/
  > Eddie Osefo, husband of The Real Housewives of Potomac star Wendy Osefo, shared a tribute post to his wife for her “courage and bravery” in 2026 amid the fallout from their fraud arrests, where he suggested that Netflix should make a movie to tell their story “when the dust settles, and the truth is finally ...
- Thu 31 Dec | Inquisitr | Netflix stock falls 33.5% in a year without a megahit show
  https://www.inquisitr.com/netflix-stock-fell-33-5-2026-while-disney/
  (page: did not load (403))
## INTC  (8 leads)
- Fri 01 Jan | CTech by Calcalist | Intel appoints new chief accounting officer with $6 million in bonuses and stock awards
  https://www.calcalistech.com/ctechnews/article/sdcorkyz3
  > Intel appoints new chief accounting officer with $6 million in bonuses and stock awards Vishnu Gangaswamy Venkatesh will join Intel in February with a $575,000 salary, a $1 million sign-on bonus and a $5 million equity award designed largely to replace compensation he is leaving behind at Sanmina.
- Fri 01 Jan | Blockchain News | Intel (INTC) Stock Price Prediction: $55.66 tests support as analysts split between $50 and $160
  https://blockchain.news/news/20270101-price-prediction-intc-5566-tests-support-as-analysts-split
  > Price action: a shallow pullback, not a clean breakdown Intel (INTC) finished at $55.66, down 0.96%, after trading in a $56.86 to $54.91 range over the last 24 hours.
- Fri 01 Jan | Stocktwits | INTC Stock Slides Overnight: Intel Sees Nvidia Taking AI Server CPU Share — But Bets AI Agents Could Double Its Opportunity
  https://stocktwits.com/news-articles/markets/equity/intc-stock-intel-nvidia-ai-server-cpu-share-ai-agents-double-opportunity/cN5jjaBR9vO
  > Shares of Intel (INTC) fell over 2% overnight heading into Wednesday after the company said it expects the company to lose share in the chips that coordinate AI servers as rivals such as Nvidia (NVDA) build their own.
## LLY  (8 leads)
- Fri 01 Jan | AD HOC NEWS | Eli Lilly's Discount Push Meets Novo's Glemway as Self-Pay Economics Take Center Stage
  https://www.ad-hoc-news.de/boerse/news/unternehmensnachrichten/eli-lilly-s-discount-push-meets-novo-s-glemway-as-self-pay-economics-take-center-stage/70716326
  > Eli Lilly's opening offer for 2027 hinges on a question that headline prescription counts cannot answer: how many patients stick with treatment once the promotional pricing runs out. Cheaper entry points widen the funnel, but they do not tell investors what the back end of the funnel is worth.
- Fri 01 Jan | TipRanks | Eli Lilly (LLY) Heats Up Obesity Drug Rivalry with Novo Nordisk with New Year Discount
  https://www.tipranks.com/news/eli-lilly-lly-opens-the-new-year-by-launching-an-obesity-drug-discount-war-with-novo-nordisk
  (page: did not load (403))
- Fri 01 Jan | JournalArta | Eli Lilly Stock Dividend Rises 15%; Abbott’s Rises 6%
  https://journalarta.com/en/2027/01/01/eli-lilly-raises-dividend-15-abbott-lifts-payout-for-55th-straight-year/
  > Eli Lilly Raises Dividend 15%, Abbott Lifts Payout for 55th Straight Year Eli Lilly’s quarterly dividend will rise to $1.99 per share, while Abbott’s will reach $0.67. Their first payments at the new rates are due in 2027.
Read 85 lead pages for you (logged in the research log); open a page only where the excerpt is not enough.
- No leads: TMGH, ORAS, CLHO, EMFD, EGAL, SKPC.
