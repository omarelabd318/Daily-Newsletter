# Desk brief, Saturday, December 5, 2026

Built by run_data.py. Work for the run, not for publication.

## Steps
- **intraday**: ok in 26s (GitHub Actions). GLOBAL week and month: hourly from TradingView, brent, gold_usd, dxy, btc
- **rates**: ok in 0s (GitHub Actions). Rates: VIX to 2026-12-04 (21.67); Treasury yields to 2026-12-03 (10-year 5.08%).
- **valuation**: ok in 25s (GitHub Actions). LLY: $1.34tn, P/E (last 12 months) 44.5, Forecast P/E (fiscal 2026) 39.8 (the four quarters to Sep 2026)
- **movers**: ok in 20s (GitHub Actions). Market values: 39 of 39 updated
- **calendar**: ok in 0s (GitHub Actions). 2027-02-18 MSFT dividend 0.98
- **indicators**: ok in 0s (GitHub Actions). indicators: 49 series; EGX30 down, RSI 48.6
- **fairvalue**: ok in 1s (GitHub Actions). fair value: 53 stocks, k 16.4%, median P/E 9.7; cheapest AMOC +105%, MASR +78%, ORWE +75%; dearest ARAB -66%, LCSW -68%, BTFH -72%
- **views**: ok in 0s (GitHub Actions). Views: nothing to change.
- **results**: ok in 63s (GitHub Actions). 
- **news**: ok in 105s (GitHub Actions). 
- **leads**: ok in 88s (GitHub Actions). 
- **sources**: english.mubasher.info: 55 failed, 0 needed a retry (fetch_intraday.py, fetch_valuation.py, fetch_movers.py); query2.finance.yahoo.com: 2 failed, 0 needed a retry (fetch_intraday.py); data.sec.gov: 7 failed, 0 needed a retry (results_due.py); news.google.com: 0 failed, 9 needed a retry.

## What moved (latest close against the one before)
- EGX30 50,909.90 (-0.39%); EGX70 EWI 17,492.20 (-0.54%); USD/EGP 54.01 (+0.22%); Gold 21K 5,860.00 (+1.56%); Brent 91.63 (-1.41%); S&P 500 7,297.07 (-1.47%); Nasdaq 24,186.78 (-2.37%); Bitcoin 45,020.00 (-11.31%)
- Desk stocks that moved 3% or more (each needs its leads opened and a stock line in the research log): ORCL -9.5%, NVDA -7.9%, AVGO -7.9%, INTC -7.3%, MFPC -4.9%, EFID -4.1%, AMOC -3.8%, MSFT -3.7%, TSLA -3.4%, ORAS -3.0%, NFLX -3.0%.
- Trend and momentum worth a mention (description only, never a reason on its own):
    - ABUK: Turning down: below both its 50-day average (16.0% under) and its 200-day (13.7% under), though the 50-day is still above the 200-day; RSI 28, washed out: below 30.
    - AMZN: No clear trend: 0.6% below its 50-day average and 2.8% above the 200-day; RSI 48, neither stretched nor washed out; momentum turned down today (MACD crossed its signal line).
    - MSFT: No clear trend: 12.9% below its 50-day average and 0.6% above the 200-day; RSI 27, washed out: below 30.
    - ORCL: In a downtrend: below its 50-day average, which is below the 200-day; RSI 35, neither stretched nor washed out; momentum turned down today (MACD crossed its signal line).

## Movers that still need a reason (top five each way, 5% or more)
- US S (SentinelOne) +20.0%; US DOCU (DocuSign) +15.1%; US FTNT (Fortinet) +8.3%; US AKAM (Akamai Technologies) +7.3%; US ULTA (Ulta Beauty) +5.9%; US CBRS (Cerebras Systems) -17.7%; US CRWV (CoreWeave) -12.2%; US NBIS (Nebius Group) -11.5%; US CLS (Celestica) -10.9%; US IONQ (IonQ) -10.5%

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
- Sat 05 Dec | Investify | UBL Share Price Today - United Bank Ltd
  https://www.investify.pk/company/UBL/quote
- Fri 04 Dec | Investify | UBL Financial Results & Fundamentals - United Bank Ltd
  https://www.investify.pk/company/UBL/fundamentals
- Fri 04 Dec | Investify | UBL Stock Discussion and Investor Sentiment - United Bank Ltd
  https://www.investify.pk/company/UBL/discussion
- Fri 04 Dec | Investify | UBL Company Profile - United Bank Ltd
  https://www.investify.pk/company/UBL/profile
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
- Wed 02 Dec | Yahoo Finance | AM Best Affirms Credit Ratings of Mohandes Insurance Company
  https://finance.yahoo.com/healthcare/articles/am-best-affirms-credit-ratings-152500536.html
## MFPC -4.9%  Misr Fertilizers Production Company MOPCO
- no headlines found
## ACTF -4.6%  Act Financial
- no headlines found

# US 2026-12-04
## S +20.0%  SentinelOne
- Sat 05 Dec | Yahoo! Finance Canada | SentinelOne, Inc. (S) Stock Forecasts
  https://ca.finance.yahoo.com/research/reports/MS_0P0001MRB1_AnalystReport_1796432666000
  (page: only 4 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Sat 05 Dec | Yahoo Finance | SentinelOne, Inc. (S) Stock Forecasts
  https://finance.yahoo.com/research/reports/MS_0P0001MRB1_AnalystReport_1796432666000
  (page: only 4 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Sat 05 Dec | Yahoo Finance | Here's Why SentinelOne Stock Surged on Friday
  https://finance.yahoo.com/markets/stocks/articles/heres-why-sentinelone-stock-surged-000506782.html
  > Shares of SentinelOne (NYSE:S) popped 20% on Friday after the cyber guardian raised its full-year sales and earnings forecast. Image source: Getty Images. Now it's flashing again, for an under-the-radar company less than 1/100th the size of the first stock it flagged.
- Sat 05 Dec | Pluang | SentinelOne raised its fiscal 2027 outlook afte...
  https://pluang.com/en/news-feed/sentinelone-naikkan-panduan-fy2027-saham-melonjak
  (page: did not load (403))
## DOCU +15.1%  DocuSign
- Fri 04 Dec | Yahoo Finance | DocuSign stock soars 15% to highest level in 18 months. Why one analyst thinks it's a buy.
  https://finance.yahoo.com/markets/stocks/article/docusign-stock-soars-15-to-highest-level-in-18-months-why-one-analyst-thinks-its-a-buy-215523800.html
  > DocuSign (DOCU) stock rallied to its highest level in over a year on Friday, thanks to a solid earnings report and raised outlook. After last night's closing bell, DocuSign said that it earned an adjusted $1.25 per share in the third quarter, beating the $1.18 that analysts expected.
- Fri 04 Dec | 24/7 Wall St. | DocuSign Jumped 14% After Earnings. Here’s How Much That Move Was Worth to WCLD
  https://247wallst.com/investing/etf/2026/12/04/docusign-jumped-14-after-earnings-heres-how-much-that-move-was-worth-to-wcld/
  > DocuSign Jumped 14% After Earnings. Here’s How Much That Move Was Worth to WCLD DocuSign (NASDAQ:DOCU | DOCU Price Prediction) was up 14.46% at $87.81 as of 2:33 PM ET on Dec. 4, the session after its quarterly earnings report. MLQ.ai reported the stock jumped 21% at the open.
- Fri 04 Dec | kalkine.com | DocuSign (NASDAQ:DOCU) Stock Jumps 16% After Q3 Revenue Rises 9.6% and Full-Year Guidance Is Raised
  https://kalkine.com/news/earnings/docusign-nasdaqdocu-stock-jumps-16-after-q3-revenue-rises-96-and-full-year-guidance-is-raised
  > - DOCU shares are trading up 16.12% at $89.09 today. - Third-quarter Revenue rose 9.6% to $896.9 million. - Non-GAAP Operating Margin reached a record 33.4%. - Full-year revenue guidance is now $3,513 million to $3,515 million. DocuSign (NASDAQ:DOCU) shares are trading up 16.12% at $89.09 today. [Figures on the page: nine months; one quarter. Check which one each figure is.]
- Fri 04 Dec | Yahoo Finance | Earnings Beat Might Change The Case For Investing In DocuSign (DOCU)
  https://finance.yahoo.com/markets/stocks/articles/earnings-beat-might-change-case-162335077.html
  > - DocuSign reported fiscal Q3 2027 revenue of US$896.91 million and net income of US$110.62 million, with earnings per share ahead of the same period last year and full year revenue guidance raised to about US$3.51 billion to US$3.52 billion.
## FTNT +8.3%  Fortinet
- Sat 05 Dec | Trefis | Fortinet Stock: 9 Straight Green Days, Up 43%
  https://www.trefis.com/stock/ftnt/articles/631635/fortinet-stock-9-straight-green-days-up-43/2026-12-05
  > Fortinet Stock: 9 Straight Green Days, Up 43% Shares of Fortinet (FTNT) have closed higher in each of the last 9 sessions, a cumulative gain of 43.1%. That added about $39.4 billion to the company’s market value, which now stands at about $130.9 billion.
- Sat 05 Dec | MarketBeat | Fortinet (NASDAQ:FTNT) Stock Rating Cut to "Hold" at Wall Street Zen
  https://www.marketbeat.com/instant-alerts/analyst-fortinet-nasdaq-ftnt-stock-rating-cut-to-hold-at-wall-street-zen-2026-12-05/
  > Fortinet (NASDAQ:FTNT) Stock Rating Cut to "Hold" at Wall Street Zen - Wall Street Zen downgraded Fortinet from “buy” to “hold.” The broader analyst consensus is also “hold,” with 23 holds, 12 buys and six sells, and an average price target of $153.58.
- Fri 04 Dec | Barron's | The Case for Cybersecurity Stock Fortinet Getting a Billings Bump in 2027
  https://www.barrons.com/articles/fortinet-stock-price-cybersecurity-analyst-b2f1058e
  (page: did not load (401))
- Fri 04 Dec | MarketBeat | Fortinet (NASDAQ:FTNT) Shares Up 8.3% Following Analyst Upgrade
  https://www.marketbeat.com/instant-alerts/price-fortinet-nasdaq-ftnt-shares-up-83-following-analyst-upgrade-2026-12-04/
  > Fortinet (NASDAQ:FTNT) Shares Up 8.3% Following Analyst Upgrade - Fortinet shares rose 8.3% to $178.25 after BTIG Research raised its price target from $186 to $199 and maintained a Buy rating; trading volume was 62% above average.
## AKAM +7.3%  Akamai Technologies
- Sat 05 Dec | Simply Wall St | Missed Out On Akamai Technologies' Run? Here's The Bet Holders Made
  https://simplywall.st/stocks/us/software/nasdaq-akam/akamai-technologies/news/missed-out-on-akamai-technologies-run-heres-the-bet-holders/amp
  > If you only skimmed the headlines about Akamai Technologies wrestling with falling net margins and rising capital demands, you might not expect the share price story that followed. Holding Akamai Technologies over the past year would have returned 30.3%, including dividends.
- Sat 05 Dec | Kalkine Media | Capital World Investors Reveals 10.5% Ownership Stake in Akamai Technologies
  https://kalkinemedia.com/us/news/announcements/capital-world-investors-reveals-105-ownership-stake-in-akamai-technologies
  > On December 3, 2026, Capital World Investors submitted an amended Schedule 13G to the SEC, reporting beneficial ownership of 15,175,665 shares of Akamai Technologies, Inc. (NASDAQ:AKAM) Technology Akamai Technologies Inc (NASDAQ:AKAM) 108.82 USD 0.000 0.000% Last Updated at: 2026-12-04T21:00:00Z common stock as of November 30, 2026.
- Sat 05 Dec | Quantisnow | AKAM: Capital World Investors reports 10.5% stake in Akamai
  https://www.quantisnow.com/insight/amendment-sec-form-schedule-13ga-filed-by-akamai-technologies-inc-6817893
  (page: did not load (403))
- Sat 05 Dec | GuruFocus | Capital World Investors Adds 3.23 Million Akamai Technologies (AKAM) Shares in November 2026
  https://www.gurufocus.com/news/9241122/capital-world-investors-adds-323-million-akamai-technologies-akam-shares-in-november-2026
  > A $303 Million Open-Market Purchase Capital World Investors (Trades, Portfolio) expanded its stake in Akamai Technologies Inc AKAM on Nov. 30, 2026, adding 3,226,705 shares at a trade price of $94.10. The transaction carried an estimated value of roughly $303.6 million and lifted the firm's total holding to 15,175,665 shares.
## ULTA +5.9%  Ulta Beauty
- Sat 05 Dec | The Globe and Mail | Here's Why Ulta Beauty Stock Popped on Friday
  https://www.theglobeandmail.com/investing/markets/stocks/NFLX/pressreleases/9151261/heres-why-ulta-beauty-stock-popped-on-friday/
  > - Ulta is expanding its store count in the U.S. - Profits are growing even faster than sales. Shares of Ulta Beauty (NASDAQ:ULTA) rallied more than 5% on Friday after the beauty products retailer lifted its full-year revenue and earnings targets. Missed AI’s "Act 1"?
- Sat 05 Dec | Yahoo Finance | Here's Why Ulta Beauty Stock Popped on Friday
  https://finance.yahoo.com/markets/stocks/articles/heres-why-ulta-beauty-stock-035825690.html
  > Shares of Ulta Beauty (NASDAQ:ULTA) rallied more than 5% on Friday after the beauty products retailer lifted its full-year revenue and earnings targets. Image source: Getty Images. Now it's flashing again, for an under-the-radar company less than 1/100th the size of the first stock it flagged.
- Sat 05 Dec | The Motley Fool | Here's Why Ulta Beauty Stock Popped on Friday
  https://www.fool.com/investing/2026/12/04/here-is-why-ulta-beauty-stock-popped-on-friday/
  > Shares of Ulta Beauty (ULTA +5.88%) rallied more than 5% on Friday after the beauty products retailer lifted its full-year revenue and earnings targets. Image source: Getty Images. Ulta's growth strategy is working
- Fri 04 Dec | GuruFocus | Ulta Beauty (ULTA) Stock Valuation: Why Shares Look Modestly Overvalued
  https://www.gurufocus.com/news/9240801/ulta-beauty-ulta-stock-valuation-why-shares-look-modestly-overvalued
  > Ulta Beauty Inc ULTA has been on a notable run. The stock gained 5.88% in a single trading day and climbed 19.46% over the past three months, bringing its share price to $673.89 as of December 04, 2026.
## CBRS -17.7%  Cerebras Systems
- Sat 05 Dec | Yahoo Finance | Cerebras Systems (CBRS) Just Fell 18%. Is Confidence Cracking?
  https://finance.yahoo.com/markets/stocks/articles/cerebras-systems-cbrs-just-fell-020604318.html
  > (NASDAQ:CBRS) is one of the 10 Stocks Investors Are Fleeing. Shares in Cerebras Systems fell 17.71 percent on Friday to finish at $105.36 apiece, as investors cashed in on 44 percent gains accumulated over the past six days of rally, while digesting weaker-than-expected employment data. Additionally, Cerebras Systems Inc.
- Fri 04 Dec | Yahoo Finance UK | Leverage Shares 3x Long Cerebras Systems (CBRS) ETP (3CBR.DE) interactive stock chart
  https://uk.finance.yahoo.com/quote/3CBR.DE/chart/
  (page: did not load (404))
- Fri 04 Dec | MarketBeat | Cerebras Systems (NASDAQ:CBRS) Shares Down 17.7% After Insider Selling
  https://www.marketbeat.com/instant-alerts/price-cerebras-systems-nasdaq-cbrs-shares-down-177-after-insider-selling-2026-12-04/
  > Cerebras Systems (NASDAQ:CBRS) Shares Down 17.7% After Insider Selling - Cerebras shares fell 17.7% to $105.36 on Friday, with trading volume 64% above its average.
- Fri 04 Dec | MarketBeat | CBRS News Today | Why did Cerebras Systems stock drop today?
  https://www.marketbeat.com/stocks/NASDAQ/CBRS/news/
  (page: did not load (403))
## CRWV -12.2%  CoreWeave
- Sat 05 Dec | Seeking Alpha | CoreWeave: The Cost Of Chasing Growth
  https://seekingalpha.com/article/4975054-coreweave-cost-of-chasing-growth
  (page: did not load (403))
- Sat 05 Dec | Investing.com | Stocks most exposed to an AI selloff: CoreWeave leads the decline
  https://www.investing.com/news/stock-market-news/stocks-most-exposed-to-an-ai-selloff-coreweave-leads-the-decline-93CH-5067514
  (page: did not load (403))
- Sat 05 Dec | Yahoo Finance | CoreWeave (CRWV) Faces Wall Street Reality Check
  https://finance.yahoo.com/markets/stocks/articles/coreweave-crwv-faces-wall-street-014720736.html
  > (NASDAQ:CRWV) is one of the 10 Stocks Investors Are Fleeing. CoreWeave snapped a five-day winning streak on Friday, slashing 12.23 percent to close at $47.94 apiece, tracking the broader market's fall, dragged down by a selloff in technology stocks.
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
- Changed since the last run: nothing by 10 points or more.
- Figures to check before trusting (a P/E under 3 or upside above 80%): AMOC (P/E 4.4, +105%).
- In the ten cheapest or dearest with no note: ORWE, EMFD, MCQE, EAST, QNBE, MTIE, MHOT, ZMID, AMIA, BINV, ARAB.

## Due today
- Nothing beyond the daily steps.

## News leads by stock (stock_news.py; all leads for stocks that moved 2% or more, three for the rest)
News leads for the last 2 days, 2026-12-05. Open each story before using it.
## COMI  (8 leads)
- Sat 05 Dec | تليجراف مصر | احصل على 40 ألف جنيه مقدمًا.. تفاصيل شهادة CIB الجديدة 2026
  https://www.egypttelegraph.com/article/302914/احصل-على-40-ألف-جنيه-مقدمًا-تفاصيل
  > طرح البنك التجاري الدولي مصر CIB شهادة ادخار جديدة بعائد ثابت يُصرف مقدمًا بنسبة 40%، لمدة 3 سنوات، اعتبارًا من 4 ديسمبر 2026، بحد أدنى للشراء يبلغ ألف جنيه ومضاعفات الألف جنيه. وتتيح الشهادة للعملاء الحصول على إجمالي العائد مقدمًا عند ربطها، فيما يبلغ العائد الفعلي السنوي 18.56%، وفقًا للتفاصيل المعلنة من البنك.
- Sat 05 Dec | بنكي | حساب توفير كل يوم — البنك التجاري الدولي-CIB
  https://www.bankygate.com/products/savings/24
  > - أقل مبلغ لفتح الحساب - عايز أعلى عائد على فلوسي - 10,000 ج.م – 50,000 ج.م2% - 10,000 ج.م – 250,000 ج.م2% - 100,000 ج.م فأكثر6% - 500,000 ج.م فأكثر9% - 500,000 ج.م فأكثر9.5% - 1,000,000 ج.م فأكثر10%
- Sat 05 Dec | بنكي | الشهادة الدولارية 5 سنوات — البنك التجاري الدولي-CIB
  https://www.bankygate.com/products/cds/201
  > الشهادة الدولارية 5 سنوات توفر عائدًا ثابتًا 4.25% سنويًا يُصرف شهريًا، لكنها تتطلب ربط الأموال لمدة 5 سنوات، ما يجعلها مناسبة للمدخرات طويلة الأجل. - عائد ثابت 4.25% سنويًا. - مدة طويلة تبلغ 5 سنوات.
## TMGH  (8 leads)
- Fri 04 Dec | برس بي | من ربح ومن خسر في أنشط الأسهم؟ طلعت مصطفى يكسب 17مليار وكرستمارك تفقد 25%
  https://arabic.pressbee.net/show11162503.html?title=من-ربح-ومن-خسر-في-أنشط-الأسهم-طلعت-مصطفى-يكسب-17مليار-وكرستمارك-ت
  (page: did not load (403))
- Fri 04 Dec | PropNewsTime | TMG's ICON partners with Egypt's sovereign fund to develop three luxury hotels on Nile Corniche
  https://propnewstime.com/latestnewsstories/NDIwMzE=/tmg-s-icon-partners-with-egypt-s-sovereign-fund-to-develop-three-luxury-hotels-on-nile-corniche
  > The Gulf conflict has disrupted global supply chains, pushed... REITs have changed the way commercial real estate is owned a... Talaat Moustafa Group Holding (TMG), through its hospitality arm ICON, has signed a strategic partnership with the Sovereign Fund of Egypt (TSFE) to develop three luxury hotels with approximately 1,800 rooms on Cairo's Nile Corniche.
- Fri 04 Dec | the afro times | Talaat Moustafa Group Commits Over $1 Billion for Three-Hotel Nilefront Project in Cairo
  https://www.theafrotimes.com/news/local_news/8abf27f1-0d4f-4612-be21-e34b1e59b8d5
  (page: did not load (429))
- Fri 04 Dec | CNN الاقتصادية | «طلعت مصطفى» تضخ مليار دولار لتطوير أرض الحزب الوطني بميدان التحرير
  https://cnnbusinessarabic.com/finance-markets/1153806/طلعت-مصطفى-تضخ-مليار-دولار-لتطوير-أرض-الحزب-الوطني-المنحل-بميدان-التحرير
  > «طلعت مصطفى» تضخ مليار دولار لتطوير أرض الحزب الوطني بميدان التحرير تاريخ النشر: قبل يومين «طلعت مصطفى» تضخ مليار دولار لتطوير أرض الحزب الوطني المنحل بميدان التحرير (أرشيفية)
- Fri 04 Dec | آراب فاينانس | TMG, ADQ, Modon to develop Ras El-Hekma project
  https://www.arabfinance.com/en/news/12237
- Fri 04 Dec | شبكة تواصل الإخبارية | 800 مليار جنيه قيمة أصول «طلعت مصطفى» ومستهدف زيادتها 4 أضعاف
  https://twaslnews1.twaslnews.com/8801209/
- Fri 04 Dec | العربي الجديد | صفقة حكومية غامضة في مصر: منح طلعت مصطفى أرض "الحزب الوطني"
  https://www.alaraby.co.uk/economy/صفقة-حكومية-غامضة-في-مصر-منح-طلعت-مصطفى-أرض-الحزب-الوطني
- Thu 03 Dec | Billionaires.Africa | Hisham Talaat Moustafa Invests $1 Billion in Cairo
  https://www.billionaires.africa/2026/12/03/egyptian-billionaire-hisham-talaat-moustafa-commits-1-billion-to-new-cairo-hotel-project/
## ETEL  (5 leads)
- Sat 05 Dec | مجلة البوصلة الاقتصادية | سهم المصرية للاتصالات يتصدر أنشط الأسهم بالبورصة بقيمة تداول 5.5 مليار جنيه خلال الأسبوع
  https://alboslanews.com/أسواق-مال/سهم-المصرية-للاتصالات-يتصدر-أنشط-الأسهم-بالبورصة-بقيمة-تداول-55-مليار-جنيه-خلال-الأسبوع-432023
  > سهم المصرية للاتصالات يتصدر أنشط الأسهم بالبورصة بقيمة تداول 5.5 مليار جنيه خلال الأسبوع السبت 05 ديسمبر 2026 -10:53 تصدر سهم المصرية للاتصالات المركز الأول في ترتيب الأسهم من حيث قيم التداول بدون الصفقات في البورصة المصرية خلال جلسات الأسبوع الماضي، بقيمة تداول بلغت 5.5 مليار جنيه وبنسبة 11%، وبحجم تداول 41.5 مليون ورقة.
- Fri 04 Dec | العالم اليوم | المصرية للاتصالات يتصدر انشط الأسهم بالبورصة خلال أسبوع بقيمة 5.56 مليار جنيه
  https://alalamelyoum.co/299209/
  (page: did not load (403))
- Thu 03 Dec | scanx.trade | Tejas Networks deploys 400 Gbps optical solution on Telecom Egypt network
  https://scanx.trade/stock-market-news/companies/tejas-networks-deploys-high-capacity-optical-solution-telecom-egypt/57742158
  > Tejas Networks deploys 400 Gbps optical solution on Telecom Egypt network - Tejas Networks deployed TJ1600 optical transport on Telecom Egypt - Solution validated for 400 Gbps transmission on live network - Platform supports up to 1.2 Tbps per channel capacity - Deployment supports Telecom Egypt's fiberization and digital transformation goals
## SWDY  (1 leads)
- Fri 04 Dec | جريدة باور نيوز الاخبارية | أحمد فتحي السويدي.. خبير الطاقة ومهندس توسعات «السويدي إليكتريك» في الخليج وصفقات تتجاوز حدود التصنيع
  https://powernews.cc/?p=295830
  > في سباق محموم نحو بناء شبكات المستقبل وتأمين الطاقة في منطقة الخليج، لم تعد القوة الصناعية وحدها كافية لحسم الصفقات الكبرى؛ بل بات الرهان الحقيقي على القيادة القادرة على قراءة تحولات السوق وتحويل الإمكانات الفنية إلى عقود على أرض الواقع.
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
- Sat 05 Dec | Pioneers Misr | إي إف جي هيرميس تنفذ طروحات بمليار دولار في مصر وتستهدف 6 إدراجات جديدة خلال 2027
  https://pioneersmisr.com/125064/
  > تستعد إي إف جي هيرميس لمواصلة نشاطها في سوق الطروحات المصرية خلال عام 2027، مع توقعات بإدارة ما بين خمسة وستة طروحات عامة أولية جديدة، حال تراجع التوترات الجيوسياسية، وذلك بعد تنفيذ أربعة طروحات بالبورصة المصرية خلال 2026، بقيمة إجمالية قاربت مليار دولار.
- Sat 05 Dec | المنصة 360 | إي إف جي هيرميس تقود انتعاشة الطروحات في مصر بمليار دولار.. و6 طروحات جديدة خلال 2027
  https://elmanasa360.com/egypt-news/إي-إف-جي-هيرميس-تقود-انتعاشة-الطروحات/
  > تواصل إي إف جي هيرميس، بنك الاستثمار التابع لمجموعة إي إف جي القابضة، تعزيز ريادتها في أسواق المال المصرية والإقليمية، بعد نجاحها في تنفيذ أربعة طروحات عامة أولية بالبورصة المصرية خلال عام 2026، بقيمة إجمالية بلغت نحو مليار دولار، وسط توقعات بتنفيذ ما بين خمسة وستة طروحات جديدة خلال عام 2027، حال انحسار التوترات الجيوسياسية.
- Fri 04 Dec | Forbes Middle East | إي إف جي هيرميس الإمارات تتصدر شركات الوساطة في سوق دبي المالي خلال نوفمبر بتداولات 3.37 مليار دولار
  https://www.forbesmiddleeast.com/ar/money/markets/efg-hermes-tops-dubai-financial-market-brokerage-firms-in-november-with-$337-billion-in-trading-value
  (page: only 0 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## JUFO  (1 leads)
- Fri 04 Dec | Dairy Business Middle East & Africa | Juhayna introduces lactose-free greek yogurt
  https://dairybusinessmea.com/2026/12/04/juhayna-introduces-lactose-free-greek-yogurt/
  > The introduction comes as demand for functional and specialized dairy products continues to rise across Egypt and the Middle East region. EGYPT – Juhayna Food Industries has expanded its health-focused dairy portfolio with the launch of Juhayna greek yogurt lactose free, offering consumers a nutritious and easy-to-digest yogurt option without compromising on taste or texture. [Figures on the page: standalone; consolidated; first half; one quarter. Check which one each figure is.]
## MFPC  (8 leads)
- Sat 05 Dec | مقالات نيوز - | أبوقير للأسمدة تفقد 5.7 مليار جنيه من قيمتها السوقية بعد أنباء الدمج مع موبكو – مقالات نيوز
  https://ar.mqalat.nl/37238/
  > حققت شركة أبوقير للأسمدة خسائر سوقية بلغت نحو 5.7 مليار جنيه خلال تعاملات الأسبوع الماضي بالبورصة المصرية، لتتراجع قيمتها السوقية إلى 87.1 مليار جنيه، بالتزامن مع انخفاض سعر سهم الشركة عقب الإعلان عن دراسة دمجها مع شركة مصر لإنتاج الأسمدة «موبكو» في كيان استثماري جديد.
- Sat 05 Dec | بوابة الشروق | أبوقير للأسمدة تخسر 5.6 مليار جنيه من قيمتها السوقية بعد إعلان الحكومة دراسة دمجها مع موبكو
  https://www.shorouknews.com/mobile/news/view.aspx?cdate=05122026&id=a3b6ae7c-9be6-4bf8-a068-29eef1c2ea06
  > خسرت شركة أبوقير للأسمدة خلال تعاملات الأسبوع الماضى بالبورصة نحو 5.7 مليار جنيه من قيمتها السوقية لتصل إلى 87.1 مليار جنيه بالتزامن مع هبوط أسعار أسهمها عقب إعلان الحكومة دراسة دمجها في شركة مصر لإنتاج الأسمدة موبكو.
- Fri 04 Dec | جريدة باور نيوز الاخبارية | الحكومة تستعد لطرح شركة جديدة بالبورصة في يناير.. وتدرس استحواذاً بين «أبو قير للأسمدة» و«موبكو»
  https://powernews.cc/?p=295821
  > كشف الدكتور هاشم السيد، مساعد رئيس الوزراء والرئيس التنفيذي لوحدة إدارة شركات الدولة، عن اعتزام الحكومة طرح شركة جديدة في البورصة المصرية خلال شهر يناير المقبل، ضمن برنامج الطروحات الحكومية، مرجحاً أن تنتمي إلى قطاع الصناعات المعدنية أو الصناعات الكيماوية.
- Fri 04 Dec | بوابة أخبار اليوم الإلكترونية | «موبكو - أبوقير».. مصر تحوّل فائض الأسمدة إلى قوة تصديرية
  https://akhbarelyom.com/news/newdetails/4917986/1/-موبكو--أبوقير--مصر-تحوّل-فائض-الأسمدة-إ
  > تقرير - إيمان صلاح الدين من إعادة هيكلة الأصول الحكومية إلى بناء كيان صناعي قادر على المنافسة عالمياً.. لماذا تكتسب دراسة دمج موبكو وأبوقير أهمية تتجاوز حدود الشركتين؟
- Fri 04 Dec | Pioneers Misr | إيقاف التداول على سهمي «أبوقير للأسمدة» و«موبكو» لحين الرد على البورصة بشأن أنباء الاندماج
  https://pioneersmisr.com/124884/
- Thu 03 Dec | اخبارك نت | «أبوقير للأسمدة» و«موبكو» تكشفان تفاصيل دراسة إنشاء كيان استثماري أكبر بقطاع الأسمدة | أموال الغد
  https://akhbarak.net/news/details/49584332/4/أبوقير-للأسمدة-و-موبكو-تكشفان-تفاصيل-دراسة-إنشاء-كيان-استثماري-أكبر-بقطاع-الأسمدة-أموال-الغد
- Thu 03 Dec | مجلة البوصلة الاقتصادية | اندماج موبكو وأبو قير للأسمدة.. كيان يسيطر على 48% من طاقة إنتاج اليوريا في مصر
  https://alboslanews.com/زراعة/اندماج-موبكو-وأبو-قير-للأسمدة-كيان-يسيطر-على-48-من-طاقة-إنتاج-اليوريا-في-مصر-431969
- Thu 03 Dec | شبكة تواصل الإخبارية | تحرك حكومي جديد.. هل تندمج «موبكو» و«أبوقير للأسمدة»؟
  https://twaslnews1.twaslnews.com/8751869/
## EFIH  (1 leads)
- Sat 05 Dec | الأسبوع | مصر تعرض خبراتها في «إي فاينانس» على ليبيا لتعزيز التحول الرقمي والخدمات المالية
  https://www.elaosboa.com/3043723/
  > مصر تعرض خبراتها في «إي فاينانس» على ليبيا لتعزيز التحول الرقمي والخدمات المالية أكد أحمد كجوك، وزير المالية، استعداد مصر لنقل تجربتها في رقمنة وحوكمة إدارة المالية العامة وتطوير أداء السياسة المالية إلى ليبيا، في إطار تعزيز التعاون المشترك وتبادل الخبرات بين البلدين في المجالات المالية والاقتصادية.
## BQDC  (8 leads)
- Sat 05 Dec | مبتدا | الدرهم الإماراتي السبت.. 14.72 جنيه أعلى سعر للشراء.. وبنك القاهرة يقدم أقل سعر للبيع
  https://www.mobtada.com/economy/1675894/الدرهم-الإماراتي-السبت-14.72-جنيه-أعلى-سعر-للشراء-وبنك-القاهرة-يقدم-أقل-سعر-للبيع
  (page: did not load (403))
- Fri 04 Dec | شبكة تواصل الإخبارية | شهادات بنك القاهرة.. عائد يصل إلى 19.75% سنويًا والحد الأدنى 1000 جنيه
  https://twaslnews1.twaslnews.com/8845131/
  (page: did not load (403))
- Fri 04 Dec | شبكة تواصل الإخبارية | بنك القاهرة يتيح كاش باك 5% على المشتريات الدولية وفرصة للفوز بقسائم ذهبية من BTC وGEMEVA
  https://twaslnews1.twaslnews.com/8831817/
  (page: did not load (403))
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
- Thu 03 Dec | عالم الطاقة | "سيدبك" تدخل مجال تطبيقات العبوات الدوائية وفقاً لأعلى المعايير الدولية
  https://www.alamaltaqa.com/52381
  > "سيدبك" تدخل مجال تطبيقات العبوات الدوائية وفقاً لأعلى المعايير الدولية
## EFID  (2 leads)
- Fri 04 Dec | فيتو | "إيديتا للتنمية والاستثمار العقاري" تتصدر أسهم الشركات الصغيرة والمتوسطة بالبورصة نهاية الأسبوع
  https://www.vetogate.com/5784494
  > "إيديتا للتنمية والاستثمار العقاري" تتصدر أسهم الشركات الصغيرة والمتوسطة بالبورصة نهاية الأسبوع تصدر سهم «إيديتا للتنمية والاستثمار العقاري» قائمة أسهم سوق الشركات الصغيرة والمتوسطة بالبورصة المصرية، من حيث قيم التداول، دون الصفقات، خلال تعاملات نهاية الأسبوع، بعدما سجل تداولات بقيمة 15.24 مليون جنيه.
- Fri 04 Dec | شبكة تواصل الإخبارية | الزمالك يعزز شراكته مع إيديتا بإضافة شعار الشركة إلى الزي الرسمي
  https://twaslnews1.twaslnews.com/8809791/
  (page: did not load (403))
## AAPL  (8 leads)
- Sat 05 Dec | Simply Wall St | Apple Stock And 2 Tech Names Investors May Prefer After Nvidia Filing Scrutiny
  https://simplywall.st/stocks/us/semiconductors/nasdaq-txn/texas-instruments/news/apple-stock-and-2-tech-names-investors-may-prefer-after-nvid
  > Nvidia’s late 10-Q filing, internal control weaknesses and fresh scrutiny around China-related sales have jolted confidence in one of the market’s most closely watched giants. When a heavyweight stumbles, capital often starts looking for quieter corners that still offer liquidity and scale.
- Sat 05 Dec | Yahoo Finance | Warren Buffett Said He Didn't Understand Tech. Here's How Apple Became Berkshire Hathaway's Biggest Winner of All Time.
  https://finance.yahoo.com/markets/stocks/articles/warren-buffett-said-didnt-understand-004201550.html
  > Warren Buffett Said He Didn't Understand Tech. Here's How Apple Became Berkshire Hathaway's Biggest Winner of All Time. In his 1999 letter to shareholders, Warren Buffett explained why Berkshire Hathaway (NYSE:BRKB)(NYSE:BRKA) owned no tech stocks. Then, in 2016, Berkshire started buying Apple (NASDAQ:AAPL).
- Fri 04 Dec | Yahoo Finance | Apple Stocks Move Higher While AI Chip Names Slide on OpenAI Report
  https://finance.yahoo.com/markets/stocks/articles/apple-stocks-move-higher-while-184603683.html
  > This article first appeared on GuruFocus. Apple (NASDAQ:AAPL) shares rose 1.03% to $350.41 at 9:45 a.m. ET in Friday's regular session, even as the Nasdaq Composite opened 1.6% lower on renewed AI worries.
## MSFT  (8 leads)
- Sat 05 Dec | Simply Wall St | Microsoft (MSFT) Drew Fresh AI Scrutiny After Bill Gates Warned Congress
  https://simplywall.st/stocks/us/software/nasdaq-msft/microsoft/news/microsoft-msft-drew-fresh-ai-scrutiny-after-bill-gates-warne
  > - Microsoft (NasdaqGS:MSFT) watched co founder Bill Gates testify to Congress on 4 December 2026 that advanced AI could surpass human abilities in most tasks. - Gates warned lawmakers that AI driven automation may cause permanent and widespread job losses across multiple sectors of the US economy.
- Sat 05 Dec | www.tokenpost.com | Microsoft Shares Fall to $449.48 as RSI Hits Oversold Territory
  https://www.tokenpost.com/news/investing/69143
  > Microsoft (MSFT) closed at $449.48, down 2.33% on the day and below its seven-day, 20-day, 50-day and 200-day moving averages. The daily relative strength index (RSI) was 24.21, placing the reading in oversold territory. The price remained near the lower Bollinger Band at $453.51, while nearby support levels were identified at $443.36 and $437.25.
- Sat 05 Dec | Blockchain News | Microsoft (MSFT) Stock Price Prediction: Oversold at $449.48 as support at $443.36 and analyst targets stay wide
  https://blockchain.news/news/20261205-price-prediction-msft-oversold-at-44948-as-support-at
  > Price action: pressure is still in control, but the tape is stretched Microsoft (MSFT) closed at $449.48, down 2.33% on the day, with a 24-hour range of $461.01 to $446.07.
- Sat 05 Dec | FourWeekMBA | $1,000 in Microsoft at Its $21 IPO Is Worth $6.17M Today
  https://fourweekmba.com/ai-1000-in-microsoft-at-its-21-ipo-is-worth-6-17m-today/
  (page: did not load (403))
- Sat 05 Dec | The Motley Fool | Adobe and Microsoft Both Have to Answer Anthropic. Only 1 Looks Well Protected to Me.
  https://www.fool.com/investing/2026/12/05/adobe-and-microsoft-both-have-to-answer-anthropic-only-1-looks-well-protected-to-me/
- Sat 05 Dec | AD HOC NEWS | Nebius Stock: A 12% Tradegate Slide, a Short-Seller's $6 Billion Hole, and the Microsoft Deadlines T
  https://www.ad-hoc-news.de/boerse/news/unternehmensnachrichten/nebius-stock-a-12-tradegate-slide-a-short-seller-s-6-billion-hole-and-the-microsoft-deadlines-that/70648764
- Sat 05 Dec | AD HOC NEWS | Microsoft Sinks as OpenAI Misses Targets and an Outlook Outage Bites Into Cloud Growth
  https://www.ad-hoc-news.de/boerse/news/unternehmensnachrichten/microsoft-sinks-as-openai-misses-targets-and-an-outlook-outage-bites-into-cloud-growth/70648754
- Fri 04 Dec | GuruFocus | Microsoft Corp (MSFT) Stock Down 3.7% -- Now Undervalued? GF Score: 100/100
  https://www.gurufocus.com/news/9240754/microsoft-corp-msft-stock-down-37-now-undervalued-gf-score-100100
## NVDA  (8 leads)
- Sat 05 Dec | Coinpedia | Nvidia Stock Plunges 7% After SEC Filing Delay Exposes Internal Control Failures: What Went Wrong?
  https://coinpedia.org/stock-market-news/nvidia-stock-plunges-7-after-sec-filing-delay-exposes-internal-control-failures-what-went-wrong/amp/
  > Nvidia stock is facing an unexpected governance crisis on Wall Street. NVDA price crashed approximately 7% after the AI chipmaker delayed its quarterly SEC filing and disclosed material weaknesses in internal financial controls.
- Sat 05 Dec | Reuters | Nvidia delays 10-Q, admits management failings as scrutiny over Huang mounts
  https://www.reuters.com/world/china/nvidia-likely-delay-its-quarterly-financial-report-semafor-reports-2026-12-04/
  (page: did not load (401))
- Sat 05 Dec | Yahoo Finance | 3 AI Infrastructure Stocks for Investors Seeking Alternatives to Nvidia Stock
  https://finance.yahoo.com/technology/ai/articles/3-ai-infrastructure-stocks-investors-071442403.html
  > Nvidia's board just widened its probe into CEO Jensen Huang, former executive Jay Puri and export control issues, and the after hours drop of about 4% shows how quickly confidence can wobble when governance questions hit a market leader. When a giant stumbles, capital often looks for fresh AI and semiconductor exposure elsewhere.
- Sat 05 Dec | Nasdaq | Nvidia Stock Is Down More Than 40%. Is It Time to Load Up?
  https://www.nasdaq.com/articles/nvidia-stock-down-more-40-it-time-load
  (page: did not load (403))
- Sat 05 Dec | FinanceFeeds | Nvidia Stock $138.81: First Late 10-Q Since 2006, Due Dec 9
  https://financefeeds.com/nvidia-nvda-stock-138-saturday-after-late-10-q-filing-material-weakness-bull-151-bear-125/
- Sat 05 Dec | Benzinga | 'I Was Wrong': Gene Munster Surprised by Nvidia's Stock Rout After Huang's Hearing, Warns OpenAI Revenue
  https://www.benzinga.com/markets/tech/26/12/63899955/gene-munster-nvidia-selloff-openai
- Sat 05 Dec | Investor's Business Daily | S&P 500 Breaks Support As Nvidia Delays 10-Q; Fed Set To Hike
  https://www.investors.com/market-trend/stock-market-today/dow-jones-futures-sp-500-breaks-openai-nvidia-fed-rate-hike-23-hour-trading/
- Sat 05 Dec | Yahoo Finance | 3 AI Infrastructure Stocks Investors Are Watching Beyond Nvidia Stock
  https://finance.yahoo.com/technology/ai/articles/3-ai-infrastructure-stocks-investors-031435599.html
## AMZN  (8 leads)
- Sat 05 Dec | JournalArta | Amazon Stock Falls 1.65% to $254.52
  https://journalarta.com/en/2026/12/05/amazon-closes-at-254-52-leaving-its-50-day-average-as-the-first-test/
  > Amazon closes at $254.52, leaving its 50-day average as the first test Amazon fell for a third straight session as the broader market retreated. Its $254.52 close leaves the 50-day average at $255.80 as the first hurdle for a rebound. Amazon.com shares may struggle to recover while they trade below their $255.80 50-day moving average.
- Sat 05 Dec | Investing.com | Cathie Wood’s ARK sells Amazon and Shopify stock, buys Beam Therapeutics
  https://www.investing.com/news/company-news/cathie-woods-ark-sells-amazon-and-shopify-stock-buys-beam-therapeutics-93CH-5068434
  (page: did not load (403))
- Fri 04 Dec | TipRanks | Amazon Completes $13 Billion Convertible Notes Offering
  https://www.tipranks.com/news/company-announcements/amazon-completes-13-billion-convertible-notes-offering
  (page: did not load (403))
## GOOGL  (8 leads)
- Sat 05 Dec | TradingView | Key facts: Alphabet Search Ad Revenue Rises 12%; YouTube May Open Ads to Outside Firms
  https://www.tradingview.com/news/tradingview:22cde37e4a0db:0-key-facts-alphabet-search-ad-revenue-rises-12-youtube-may-open-ads-to-outside-firms/
  > Key facts: Alphabet Search Ad Revenue Rises 12%; YouTube May Open Ads to Outside Firms Less than 1 min read - Alphabet (GOOGL) reported Q3 2026 Search and other ad revenue of $63.35 billion, up 12% year over year.
- Sat 05 Dec | AD HOC NEWS | Google Bundles Premium AI Into Search as Alphabet's Spending and Legal Tab Both Climb
  https://www.ad-hoc-news.de/boerse/news/unternehmensnachrichten/google-bundles-premium-ai-into-search-as-alphabet-s-spending-and-legal-tab-both-climb/70648795
  > Alphabet shares slipped 2.3% on Tradegate on Thursday, caught in a broad pullback across AI-related equities. Reuters linked the sector-wide weakness to a Wall Street Journal report that OpenAI had fallen short of its internal revenue targets for the fourth quarter — a reminder that the market's patience with artificial-intelligence spending is not unlimited.
- Sat 05 Dec | FinanceFeeds | GOOG Stock $286: Alphabet Holds as OpenAI Report Hits Chips
  https://financefeeds.com/alphabet-goog-stock-286-friday-holds-as-openai-report-hits-ai-chips-bull-297-bear-271/
  (page: did not load (403))
- Sat 05 Dec | FXLeaders | Alphabet Stock Upgrade by Jefferies and Morgan Stanley but GOOG Fails at $300 Resistance
  https://www.fxleaders.com/news/2026/12/04/alphabet-stock-upgrade-by-jefferies-and-morgan-stanley-but-goog-fails-at-300-resistance/
  > Alphabet Stock Upgrade by Jefferies and Morgan Stanley but GOOG Fails at $300 Resistance Alphabet (GOOGL) stock has reversed towards $285 after failing twice to hold above $300, as bullish analyst recommendations, Gemini adoption and potential expansion of Google's SpaceX computing agreement struggle to offset renewed concerns about AI spending and OpenAI's slowing revenue growth.
- Fri 04 Dec | Seeking Alpha | Alphabet: The Market Still Prices A Search Company That No Longer Exists (NASDAQ:GOOGL)
  https://seekingalpha.com/article/4975012-alphabet-the-market-still-prices-a-search-company-that-no-longer-exists
- Fri 04 Dec | Timothy Sykes | Alphabet Falls 2% Today
  https://www.timothysykes.com/news/alphabet-inc-goog-news-2026-12-04/
- Fri 04 Dec | The Globe and Mail | Alphabet's SpaceX Stake Is Down About $6 Billion Since Sept. 30. Here's What It's Worth Now.
  https://www.theglobeandmail.com/investing/markets/stocks/ANT/pressreleases/9148371/alphabets-spacex-stake-is-down-about-6-billion-since-sept-30-heres-what-its-worth-now/
- Fri 04 Dec | Crypto Briefing | Alphabet’s SpaceX stake shrinks as Tesla merger talks loom
  https://cryptobriefing.com/alphabet-spacex-stake-falls-tesla-merger-talks/
## META  (8 leads)
- Sat 05 Dec | Blockchain News | Meta Platforms (META) Stock Price Prediction: $623 stock steadies near the 200-day average as Barclays keeps $880 target on AI revenue outlook
  https://blockchain.news/news/20261205-price-prediction-target-meta-623-stock-steadies-near-the-200
  > Price action: holding the mid-$620s, but not yet breaking out Meta Platforms (META) is trading in a tight band around the low- to mid-$620s, with the latest quoted price at $623.91 and the prior close at $625.70.
- Sat 05 Dec | JournalArta | META Stock Price Slips 0.29% to $625.70 in Broad Selloff
  https://journalarta.com/en/2026/12/05/meta-closes-at-625-70-as-recovery-hinges-on-647-97/
  > Meta closes at $625.70 as recovery hinges on $647.97 Meta fell for a third straight session but held up better than the S&P 500. A close above $647.97 would put its 50-day average back in view.
- Sat 05 Dec | Simply Wall St | Meta (META) Charged By EU Over Scam Ads While Nearing Huge AI Chip Leases
  https://simplywall.st/stocks/us/media/nasdaq-meta/meta-platforms/news/meta-meta-charged-by-eu-over-scam-ads-while-nearing-huge-ai
  > These developments point to a broader shift in spending and infrastructure across large tech platforms, which brings a wider peer group into focus through 53 AI infrastructure stocks.
## TSLA  (8 leads)
- Sat 05 Dec | FinanceFeeds | SPCX Stock $136.04: No Tesla Deal Yet, Lock-Up Ends Tuesday
  https://financefeeds.com/spacex-spcx-stock-136-friday-no-tesla-deal-yet-lock-up-ends-tuesday-bull-142-bear-126/
  (page: did not load (403))
- Sat 05 Dec | The Globe and Mail | A SpaceX Deal Could Reward Tesla Shareholders. Here's What to Check.
  https://www.theglobeandmail.com/investing/markets/stocks/SPCX/pressreleases/9149994/a-spacex-deal-could-reward-tesla-shareholders-heres-what-to-check/
  > - SpaceX and Tesla are reportedly discussing an all-stock deal, but neither company has announced terms. - Tesla shareholders may need a 20% premium. - A merger requires support from a majority of all outstanding Tesla shares. If you own Tesla(NASDAQ:TSLA) stock, you could soon be asked to swap it for shares of another company. [Figures on the page: nine months; one quarter. Check which one each figure is.]
- Fri 04 Dec | Yahoo Finance | Elon Musk’s Tesla Scraps AI4.5 Chip Over Memory Issues, Eyes AI5 and AI6 for Cars: Report
  https://finance.yahoo.com/technology/ai/articles/elon-musk-tesla-scraps-ai4-233005719.html
  > Benzinga and Yahoo Finance LLC may earn commission or revenue on some items through the links below. - Elon Musk said Tesla is dropping plans for its AI4.5 chip, citing memory constraints that make the intermediate upgrade impractical as the company shifts focus to its next-generation AI5 and AI6 processors.
- Fri 04 Dec | Stocks Down Under | Intel (NASDAQ:INTC) Stock Plunges 7% as AI Sell-Off Overshadows Tesla Chipmaking Hopes
  https://stocksdownunder.com/intel-stock-plunges-ai-tesla-chipmaking/
  > Why Is Intel Stock Falling Today? Intel (NASDAQ:INTC) shares plunged 7.22% to close at US$58.51 on Friday, December 4, as renewed concerns about the sustainability of AI spending weighed on semiconductor stocks. The chipmaker touched an intraday low of US$57.68, compared with Thursday’s closing price of US$63.06.
- Fri 04 Dec | CryptoRank | Tesla (Securitize Tokenized Stock): Funding, Investors, Team and Key Events
  https://cryptorank.io/price/tesla-securitize-tokenized-stock
- Fri 04 Dec | Yahoo Finance | Elon Musk says AI and robot companies will be ‘bigger than the US economy’ — and Tesla shares 'will be worth a lot’
  https://finance.yahoo.com/technology/ai/articles/elon-musk-says-ai-robot-230000808.html
- Fri 04 Dec | Nasdaq | Tesla And C Merger Not Finalized, Chair Denholm Says
  https://www.nasdaq.com/articles/tesla-and-c-merger-not-finalized-chair-denholm-says
- Fri 04 Dec | TradingView | Anthropic Overtakes Tesla, Hitting $1.7 Trillion Market Cap: But Still Trails SpaceX
  https://www.tradingview.com/news/stocktwits:bd4e149ed094b:0-anthropic-overtakes-tesla-hitting-1-7-trillion-market-cap-but-still-trails-spacex/
## JPM  (8 leads)
- Fri 04 Dec | Quantisnow | JP Morgan Chase & (JPM): JPMorgan Financial sets 3-year Meta-linked contingent income notes
  https://www.quantisnow.com/insight/sec-form-fwp-filed-by-jp-morgan-chase-co-6817789
  (page: did not load (403))
- Fri 04 Dec | TipRanks | AFM Publishes JPMorgan Chase Voting Rights Notification for QIAGEN
  https://www.tipranks.com/news/company-announcements/afm-publishes-jpmorgan-chase-voting-rights-notification-for-qiagen?utm_source=marketbeat.com&utm_medium=referral
  (page: did not load (403))
- Fri 04 Dec | Quantisnow | JP Morgan Chase & (JPM): Callable notes tied to S&P 500, EURO STOXX 50 and Nikkei 225
  https://www.quantisnow.com/insight/sec-form-fwp-filed-by-jp-morgan-chase-co-6817492
  (page: did not load (403))
## XOM  (8 leads)
- Sat 05 Dec | Energy News Network | Angola Block 15: ExxonMobil "well positioned" as it formalises a $4bn Kizomba FID
  https://energy-news-network.com/industry-news/angola-block-15-exxonmobil-kizomba-fid/
  > Angola Block 15: ExxonMobil “well positioned” as it formalises a $4bn Kizomba FID
- Sat 05 Dec | Seeking Alpha | ExxonMobil: Peak Earnings Are Priced In, Downgrade To Hold
  https://seekingalpha.com/article/4975053-exxonmobil-peak-earnings-are-priced-in-downgrade-to-hold
  (page: did not load (403))
- Fri 04 Dec | Punch Newspapers | ExxonMobil flags deepwater capacity gaps in Nigeria
  https://punchng.com/exxonmobil-flags-deepwater-capacity-gaps/
  > Global oil giant, ExxonMobil, has warned that the country’s ambition to become a regional hub for deepwater offshore projects may remain unrealised unless industrial capacity gaps, operational challenges and poor global competitiveness are addressed.
## AVGO  (8 leads)
- Sat 05 Dec | Yahoo Finance | BROADCOM CDR (CAD HEDGED) (AVGO.TO) Q1 FY2026 earnings call transcript
  https://finance.yahoo.com/quote/AVGO.TO/earnings/AVGO.TO-Q1-2026-earnings_call-529911.html
  > Toronto - Delayed Quote  CAD       Broadcom Inc. - Previous Close  13.05 - Bid 12.00 x -- - Ask 12.09 x -- - Day's Range  11.86 - 12.43 - 52 Week Range  10.55 - 18.94 - PE Ratio (TTM) 40.23 - Beta (5Y Monthly) --
- Sat 05 Dec | Nasdaq | Is Broadcom Stock a Buy After OpenAI Reportedly Fell Short of Its Sales Target?
  https://www.nasdaq.com/articles/broadcom-stock-buy-after-openai-reportedly-fell-short-its-sales-target
  (page: did not load (403))
- Fri 04 Dec | GuruFocus | Broadcom (AVGO)'s True Worth: Is the Stock Significantly Undervalued?
  https://www.gurufocus.com/news/9240808/broadcom-avgos-true-worth-is-the-stock-significantly-undervalued
  > Broadcom Inc AVGO has seen its stock decline sharply, with a daily loss of 7.89% and a three-month loss of 11.29%. As of December 4, 2026, the stock trades at $316.92 per share, yet its Earnings Per Share (EPS) stands at $7.83.
- Fri 04 Dec | Stocks Down Under | Why Are AMD and Broadcom Stocks Falling Today? OpenAI Growth Fears Trigger AI Chip Sell-Off
  https://stocksdownunder.com/why-amd-broadcom-stocks-falling-today-openai/
  > Why Are AMD and Broadcom Stocks Falling Today? Advanced Micro Devices (NASDAQ:AMD) shares closed 8.01% lower at US$451.14 on Friday, December 4 (ET), while Broadcom (NASDAQ:AVGO) shares plunged 7.82% to US$317.18 following reports that OpenAI was falling short of its internal revenue expectations.
- Fri 04 Dec | Investor's Business Daily | Stock Market Falls Amid OpenAI, Nvidia Drama; Fed Meeting, Broadcom Earnings Due
  https://www.investors.com/market-trend/the-big-picture/stock-market-falls-amid-openai-nvidia-drama-fed-meeting-broadcom-earnings-due/
- Fri 04 Dec | MarketBeat | Broadcom (NASDAQ:AVGO) Stock Falls 7.8% - Should You Sell?
  https://www.marketbeat.com/instant-alerts/price-broadcom-nasdaq-avgo-stock-falls-78-should-you-sell-2026-12-04/
- Fri 04 Dec | 재경일보 | Broadcom Shares Drop Nearly 8% as OpenAI Growth Concerns Weigh on Custom Chip Outlook
  https://news.jkn.co.kr/editions/english/post/1145761
- Fri 04 Dec | Yahoo Finance | Here's Why Broadcom Inc. (AVGO) Fell More Than Broader Market
  https://finance.yahoo.com/markets/stocks/articles/heres-why-broadcom-inc-avgo-214503218.html
## BRK.B  (8 leads)
- Sat 05 Dec | The Motley Fool | Warren Buffett Delivered a Final Warning to Wall Street in 2026. Here’s What Investors Should Do Next.
  https://www.fool.com/investing/2026/12/05/warren-buffett-delivered-a-final-warning-to-wall-street-in-2026-here-s-what-investors-should-do-next/
  > By Adria Cimino – - Warren Buffett, chairman emeritus at Berkshire Hathaway, passed away this week following a long investing career. Warren Buffett has been known for his insight and keen understanding of financial markets over more than 60 years.
- Sat 05 Dec | Українські Національні Новини (УНН) | Warren Buffett was buried in his hometown in a private ceremony
  https://unn.ua/en/news/warren-buffett-was-buried-in-his-hometown-in-a-private-ceremony
  > Warren Buffett was buried in his hometown in a private ceremony Warren Buffett was buried on December 3 in Omaha in the presence of his three children and sister. Warren Buffett was buried on Thursday, December 3, in a small ceremony attended by the billionaire investor's three children and his surviving sister.
- Sat 05 Dec | The Times of India | Warren Buffett’s best man invested $125,000 with him in 1962; 52 years later, he donated $397 million in
  https://timesofindia.indiatimes.com/world/us/warren-buffetts-best-man-invested-125000-with-him-in-1962-52-years-later-he-donated-397-million-in-berkshire-hathaway-shares-to-charity/articleshow/136457063.cms
  > ’s investment career created fortunes for several early backers, including a Columbia Business School classmate who had stood beside him at his wedding. Fred Stanback, a businessman from Salisbury, North Carolina, was Buffett’s best man when he married Susan Thompson in 1952.
## WMT  (8 leads)
- Sat 05 Dec | Venture Intelligence News | Walmart to buy back Flipkart employees’ shares under ESOP liquidity programme
  https://news.ventureintelligence.com/others/walmart-to-buy-back-flipkart-employees’-shares-under-esop-liquidity-programme
  > Bengaluru-based Flipkart , backed by Walmart, has announced a new Employee Stock Ownership Plan (ESOP) liquidity programme, allowing eligible current employees to sell up to 14.3% of their vested stock options.
- Sat 05 Dec | Mashable | Cyber Monday PS5 and PS5 Pro deals: Check deals at Amazon, Walmart, Target, and Best Buy
  https://mashable.com/tech/cyber-monday-best-ps5-live-deals-2026
  > If you are trying to get your hands on a PlayStation 5 right now, the real win is not a discount — it is simply finding one in stock at standard retail price.
- Fri 04 Dec | Around Prague | Is Walmart Open on Christmas Day 2026? Christmas Eve and New Year's Hours
  https://aroundprague.cz/en/news/us/is-walmart-open-on-christmas-2026
  (page: did not load (403))
## V  (8 leads)
- Sat 05 Dec | Investing.com | Visa officer Paul D. Fabara sells $2.9M in company stock
  https://www.investing.com/news/insider-trading-news/visa-officer-paul-d-fabara-sells-29m-in-company-stock-93CH-5068733
  (page: did not load (403))
- Sat 05 Dec | Investing.com India | Form 4 Visa Inc: Paul D. Fabara (CHIEF RISK & CLIENT SVCS OFC) For: 3 December
  https://in.investing.com/news/stock-market-news/form-4-visa-inc-paul-d-fabara-chief-risk--client-svcs-ofc-for-3-december-93CH-5741766
  (page: did not load (403))
- Sat 05 Dec | Investing.com Australia | Form 4 Visa Inc: Rajat Taneja (PRESIDENT, TECHNOLOGY) For: 3 December
  https://au.investing.com/news/stock-market-news/form-4-visa-inc-rajat-taneja-president-technology-for-3-december-93CH-4815091
  (page: did not load (403))
## ORCL  (8 leads)
- Sat 05 Dec | Dealroom | Shareholder suit accuses Ellison, Catz and Oracle's board of hyping AI data centres while Catz sold $1.8B of stock, Bloomberg Law reports
  https://app.dealroom.co/news/note/shareholder-suit-accuses-ellison-catz-and-oracle-s-board-of-hyping-ai-data-centres-while-catz-sold-1-8b-of-stock-bloomberg-law-reports
  (page: did not load (403))
- Sat 05 Dec | FinanceFeeds | Oracle Stock $97.52: 3-Year Low, Results Date Still Pending
  https://financefeeds.com/oracle-orcl-stock-97-saturday-week-ahead-three-year-low-results-date-pending-bull-108-bear-91/
  (page: did not load (403))
- Sat 05 Dec | Kotak Neo | Oracle's Five-Year CDS Widens to a Record High of 384.87 bps as 2031 Bond Yield Hits 8.47% on OpenAI Concerns
  https://www.kotakneo.com/news/global-markets/oracles-five-year-cds-widens-to-a-record-high-of-384-87-bps-as-2031-bond-yield-hits-8-47-percent-on-openai-concerns/
  > Oracle's Five-Year CDS Widens to a Record High of 384.87 bps as 2031 Bond Yield Hits 8.47% on OpenAI Concerns Oracle's five-year credit default swap widened to a record 384.87 basis points on 4 December 2026, and yields on three of its dollar bonds hit new highs.
- Sat 05 Dec | JournalArta | Oracle plunges 9.44% as OpenAI revenue concerns put $97.52 in focus
  https://journalarta.com/en/2026/12/05/oracle-plunges-9-44-as-openai-revenue-concerns-put-97-52-in-focus/
  > Oracle plunges 9.44% as OpenAI revenue concerns put $97.52 in focus Oracle closed at a 52-week low after a reported OpenAI revenue shortfall raised fresh questions about the funding behind its cloud commitments.
- Sat 05 Dec | Quantisnow | Arm and Oracle lead a chip rout, and bitcoin drops with them
  https://www.quantisnow.com/reports/2026-12-04/post-market
- Fri 04 Dec | Peradaban.id | OpenAI Revenue Concerns Drive Oracle Shares Lower
  https://peradaban.id/en/openai-revenue-pressures-oracle-shares
- Fri 04 Dec | cwibc.co.id | Oracle Shares Fall as OpenAI Revenue Concerns Pressure AI Spending
  https://cwibc.co.id/en/oracle-shares-openai-revenue-concerns
- Fri 04 Dec | Investing.com | Oracle, Avago among market cap stock movers on Friday
  https://www.investing.com/news/stock-market-news/oracle-avago-among-market-cap-stock-movers-on-friday-93CH-5067874
## COST  (8 leads)
- Sat 05 Dec | Simply Wall St | Costco Wholesale (COST) Stock Looks Above Fair Value After Its 114% Five Year Run
  https://simplywall.st/stocks/us/consumer-retailing/nasdaq-cost/costco-wholesale/news/costco-wholesale-cost-stock-looks-above-fair-value-after-its
  > Costco Wholesale has been a powerful wealth creator in recent years, and the stock now trades at a level where every dollar of earnings is under close scrutiny. With the price near US$1,105 a share, the key question for investors is how much of Costco Wholesale's future profit story is already reflected in that valuation.
- Sat 05 Dec | Yahoo Finance Singapore | Costco's holiday momentum just left analysts impressed
  https://sg.finance.yahoo.com/news/costcos-holiday-momentum-just-left-033300234.html
  > People tend to spend a lot during the holiday season, especially on gifts, family dinners, and travel expenses. At a time when expenses are higher, people often look for retailers that offer value at lower prices. That's why many of those shoppers head to Costco (COST).
- Fri 04 Dec | Around Prague | What's Open and Closed on Christmas 2026: Walmart, Target, Costco, Banks, Mail and the Stock Market
  https://aroundprague.cz/en/news/us/whats-open-and-closed-on-christmas-2026
  (page: did not load (403))
## NFLX  (8 leads)
- Sat 05 Dec | TIKR.com | No, Netflix Is Not a Value Stock: Its “P/E of 18” Includes the $2.8 Billion Break-Up Fee
  https://www.tikr.com/blog/no-netflix-is-not-a-value-stock-its-p-e-of-18-includes-the-2-8-billion-break-up-fee
  > - Netflix stock closed at $57.98 on Dec. 4, just above its Nov. 20 low and down more than half from its June 2025 peak, and a wave of bullish takes this week calls it cheap. - Its trailing P/E of about 17 counts the $2.8 billion break-up fee Warner Bros. [Figures on the page: first half; one quarter. Check which one each figure is.]
- Fri 04 Dec | MarketBeat | Netflix (NASDAQ:NFLX) Shares Down 3% - Time to Sell?
  https://www.marketbeat.com/instant-alerts/price-netflix-nasdaq-nflx-shares-down-3-time-to-sell-2026-12-04/
  > Netflix (NASDAQ:NFLX) Shares Down 3% - Time to Sell? - Netflix shares fell 3% to $57.98 in mid-day trading, with trading volume about 6% below its average.
- Fri 04 Dec | Yahoo Finance Singapore | Netflix (NFLX) Suffers a Larger Drop Than the General Market: Key Insights
  https://sg.finance.yahoo.com/news/netflix-nflx-suffers-larger-drop-214504319.html
  > Netflix (NFLX) closed the most recent trading day at $57.98, moving -3.01% from the previous trading session. The stock's change was less than the S&P 500's daily loss of 1.47%. At the same time, the Dow lost 0.77%, and the tech-heavy Nasdaq lost 2.37%.
- Fri 04 Dec | TradingKey | Netflix Inc Stock (NFLX) Closed Down by 3.01% on Dec 4: Key Drivers Unveiled
  https://www.tradingkey.com/news/market-movers/262335812-market-movers-nflx-20261204
  > Netflix Inc Stock (NFLX) Closed Down by 3.01% on Dec 4: Key Drivers Unveiled Netflix Inc (NFLX) closed down by 3.01%. The Software & IT Services sector is down by 1.62%.
- Fri 04 Dec | Kalkine Media | Netflix (NASDAQ:NFLX) Moves Past Legal Dispute As Market Scrutiny Intensifies
  https://kalkinemedia.com/us/stocks/communication/netflix-nasdaqnflx-moves-past-legal-dispute-as-market-scrutiny-intensifies
- Fri 04 Dec | Foreign Policy Journal | Netflix (NASDAQ: NFLX) Stock Trades Near A Decade-Low Valuation As $4.8B Buyback Signals Management Confidence
  https://www.foreignpolicyjournal.com/2026/12/04/netflix-nasdaq-nflx-stock-trades-near-a-decade-low-valuation-as-4-8b-buyback-signals-management-confidence/
- Fri 04 Dec | Pluang | Netflix shares are 45% below their 52-week high...
  https://pluang.com/en/news-feed/saham-netflix-turun-45-persen-waktunya-membeli
- Fri 04 Dec | AD HOC NEWS | Netflix stock: De Luca and Abdy to lead new film label
  https://www.ad-hoc-news.de/boerse/news/corporate-news/netflix-stock-de-luca-and-abdy-to-lead-new-film-label/70639189
## INTC  (8 leads)
- Fri 04 Dec | Stocktwits | SPCX Stock Dethrones Intel As Nvidia’s Biggest Holding — Druckenmiller Buys In And Tepper Ups His Stake Over 1,600%
  https://stocktwits.com/news-articles/markets/equity/spcx-stock-dethrones-intel-nvidia-biggest-holding-druckenmiller-buys-in-tepper-ups-stake/cNba0UWR9gq
  > Shares of SpaceX (SPCX) overtook Intel as Nvidia’s (NVDA) largest disclosed holding in the third quarter, while David Tepper boosted his SpaceX (SPCX) stake by 1,626% and a billionaire’s family office opened a $30.5 million position. The new investor was Stanley Druckenmiller’s Duquesne Family Office.
- Fri 04 Dec | Stocks Down Under | Intel (NASDAQ:INTC) Stock Plunges 7% as AI Sell-Off Overshadows Tesla Chipmaking Hopes
  https://stocksdownunder.com/intel-stock-plunges-ai-tesla-chipmaking/
  > Why Is Intel Stock Falling Today? Intel (NASDAQ:INTC) shares plunged 7.22% to close at US$58.51 on Friday, December 4, as renewed concerns about the sustainability of AI spending weighed on semiconductor stocks. The chipmaker touched an intraday low of US$57.68, compared with Thursday’s closing price of US$63.06.
- Fri 04 Dec | MarketBeat | Intel (NASDAQ:INTC) Stock Price Down 7.2% - Should You Sell?
  https://www.marketbeat.com/instant-alerts/price-intel-nasdaq-intc-stock-price-down-72-should-you-sell-2026-12-04/
  > Intel (NASDAQ:INTC) Stock Price Down 7.2% - Should You Sell? - Intel shares fell 7.2% to $58.51 in Friday’s mid-day trading, amid a broader semiconductor selloff sparked by reports that OpenAI’s revenue was below its target and renewed concerns about AI infrastructure spending.
- Fri 04 Dec | Yahoo Finance | Why Intel (INTC) Dipped More Than Broader Market Today
  https://finance.yahoo.com/markets/stocks/articles/why-intel-intc-dipped-more-214503853.html
  > Intel (INTC) closed at $58.83 in the latest trading session, marking a -6.72% move from the prior day. The stock trailed the S&P 500, which registered a daily loss of 1.47%. Meanwhile, the Dow lost 0.77%, and the Nasdaq, a tech-heavy index, lost 2.37%.
- Fri 04 Dec | MarketWatch | Intel Corp. stock outperforms competitors despite losses on the day
  https://www.marketwatch.com/data-news/intel-corp-stock-outperforms-competitors-despite-losses-on-the-day-6c6cd6e4-1a52e72190b4
- Fri 04 Dec | Beinsure | Intel (NASDAQ: INTC) stock falls 6% as OpenAI revenue concerns hit semiconductor shares
  https://beinsure.com/news/intel-stock-falls-as-openai-revenue-concerns-hit-semiconductor-shares/
- Fri 04 Dec | CryptoSlate | Intel Tokenized Stock (Ondo) price today, INTCon to USD chart, marketcap and volume
  https://cryptoslate.com/coins/intel-tokenized-stock-ondo/
- Fri 04 Dec | TipRanks | Intel Stock (NASDAQ:INTC) Slides Despite Foundry Customer Interest
  https://www.tipranks.com/news/intel-stock-nasdaqintc-slides-despite-foundry-customer-interest
## LLY  (8 leads)
- Sat 05 Dec | Simply Wall St | Did Clinical Trial Wins Just Shift Eli Lilly's (LLY) Investment Narrative?
  https://simplywall.st/stocks/us/pharmaceuticals-biotech/nyse-lly/eli-lilly/news/did-clinical-trial-wins-just-shift-eli-lillys-lly-investment
  > - Eli Lilly released fresh clinical data across hematology and breast cancer in late 2026, including new Jaypirca and Inluriyo results, alongside updated guidance and obesity trial readouts that point to broad pipeline activity.
- Sat 05 Dec | 매일경제 | “80% Cheaper Than in South Korea”: Mounjaro Buying Spree on Tsushima Island... Japan’s Government Hits the Brakes
  https://www.mk.co.kr/en/society/12226793
  > The manufacturer of the obesity drug Mounjaro warned that a surge in South Koreans buying the drug in Japan could leave local diabetes patients unable to get the medication they need on time.
- Sat 05 Dec | Chosunbiz | Eli Lilly warns Korean demand for Mounjaro could strain Japan supply
  https://biz.chosun.com/en/en-international/2026/12/05/BWEKM6J3RJBLPJCZIW7PO6JCHM/
  > The maker of Mounjaro warned that a rush of Koreans traveling to Japan to buy the drug could make it harder for diabetes patients in Japan to obtain supplies.
- Fri 04 Dec | ETPharma | Eli Lilly says its GLP-1 weight-loss pill has launched in China
  https://pharma.economictimes.indiatimes.com/news/pharma-industry/eli-lilly-says-its-glp-1-weight-loss-pill-has-launched-in-china/136459618
  > Beijing: Eli Lilly's orforglipron weight-loss pill has officially launched in China, with initial supplies being distributed to hospitals, pharmacies and approved e-commerce platforms nationwide, the company said in a statement on Friday.GLP-1 weight-loss pill.Novo Nordisk (NOVOb.CO), opens new tab in the world's second-largest pharmaceutical market.Innovent Biologics (1801.HK), opens new tab. - 1 min Read
- Fri 04 Dec | Yahoo Finance UK | Eli Lilly Tokenized Stock (Reality) RLLY (RLLY-USD) Live Price, News, Chart and Price History
  https://uk.finance.yahoo.com/quote/RLLY-USD/
- Fri 04 Dec | Law.com | Novo Nordisk, Eli Lilly Assert GLP-1 Label Adequacy, Seeking Summary Judgment
  https://www.law.com/thelegalintelligencer/2026/12/04/novo-nordisk-eli-lilly-assert-glp-1-label-adequacy-seeking-summary-judgment/
- Fri 04 Dec | Yahoo Finance | Eli Lilly (LLY) Could Be 6% Below Fair Value On New Cancer Data
  https://finance.yahoo.com/healthcare/articles/eli-lilly-lly-could-6-211101543.html
- Fri 04 Dec | Seeking Alpha | Eli Lilly: Late-Stage Cardiovascular Trial Risks Highlight Limitations Of Single-Biomarker Targeting
  https://seekingalpha.com/article/4974958-eli-lilly-late-stage-cardiovascular-trial-risks-highlight-limitations-of-single-biomarker-targeting
Read 76 lead pages for you (logged in the research log); open a page only where the excerpt is not enough.
- No leads: PHDC, CLHO, ALCN, EAST, EMFD.
