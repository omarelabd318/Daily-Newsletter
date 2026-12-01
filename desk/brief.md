# Desk brief, Tuesday, December 1, 2026

Built by run_data.py. Work for the run, not for publication.

## Steps
- **intraday**: ok in 27s (GitHub Actions). GLOBAL week and month: hourly from TradingView, brent, gold_usd, dxy, btc
- **rates**: ok in 1s (GitHub Actions). Rates: VIX to 2026-11-30 (21.96); Treasury yields to 2026-11-30 (10-year 4.93%).
- **valuation**: ok in 23s (GitHub Actions). LLY: $1.31tn, P/E (last 12 months) 43.6, Forecast P/E (fiscal 2026) 39.0 (the four quarters to Sep 2026)
- **movers**: ok in 18s (GitHub Actions). Market values: 39 of 39 updated
- **calendar**: ok in 0s (GitHub Actions). 2027-02-10 LLY results  2026-12-31
- **indicators**: ok in 0s (GitHub Actions). indicators: 49 series; EGX30 down, RSI 50.9
- **fairvalue**: ok in 1s (GitHub Actions). fair value: 53 stocks, k 16.6%, median P/E 9.7; cheapest AMOC +100%, ORWE +67%, MASR +64%; dearest LCSW -68%, ARAB -69%, BTFH -70%
- **views**: ok in 0s (GitHub Actions). 2026-11-04-fert-gas: on track -> right  (Judged on its date: Abu Qir Fertilizers at 72 from 77.71 (-7.3%).)
- **results**: ok in 55s (GitHub Actions). 
- **news**: ok in 100s (GitHub Actions). 
- **leads**: ok in 70s (GitHub Actions). 
- **sources**: english.mubasher.info: 4 failed, 0 needed a retry (fetch_movers.py); query2.finance.yahoo.com: 2 failed, 0 needed a retry (fetch_intraday.py); data.sec.gov: 7 failed, 0 needed a retry (results_due.py); news.google.com: 0 failed, 2 needed a retry.

## What moved (latest close against the one before)
- EGX30 51,151.80 (+0.80%); EGX70 EWI 17,718.70 (+2.04%); USD/EGP 54.50 (-0.35%); Gold 21K 5,810.00 (-0.17%); Brent 90.44 (-0.44%); S&P 500 7,344.73 (+0.65%); Nasdaq 24,479.21 (+1.45%); Bitcoin 59,551.73 (-0.09%)
- Desk stocks that moved 3% or more (each needs its leads opened and a stock line in the research log): GOOGL +7.3%, TMGH +6.2%, FWRY +4.3%, AVGO +3.8%, TSLA +3.4%, INTC +3.1%, ORCL +3.1%, MFPC +3.0%.
- Trend and momentum worth a mention (description only, never a reason on its own):
    - EMFD: In an uptrend: above its 50-day average, which is above the 200-day; RSI 54, neither stretched nor washed out; momentum turned up today (MACD crossed its signal line).
    - ETEL: No clear trend: 1.5% below its 50-day average and 24.4% above the 200-day; RSI 48, neither stretched nor washed out; momentum turned down today (MACD crossed its signal line).
    - MFPC: Turning down: below both its 50-day average (11.8% under) and its 200-day (6.2% under), though the 50-day is still above the 200-day; RSI 42, neither stretched nor washed out; momentum turned up today (MACD crossed its signal line).
    - PHDC: In a downtrend: below its 50-day average, which is below the 200-day; RSI 41, neither stretched nor washed out; the 50-day average crossed below the 200-day 2 sessions ago; momentum turned down today (MACD crossed its signal line).
    - TMGH: No clear trend: 1.8% above its 50-day average and 5.1% below the 200-day; RSI 59, neither stretched nor washed out; momentum turned up today (MACD crossed its signal line).
    - NVDA: In a downtrend: below its 50-day average, which is below the 200-day; RSI 39, neither stretched nor washed out; the 50-day average crossed below the 200-day 1 sessions ago; momentum turned up today (MACD crossed its signal line).
    - WMT: Turning up: above both its 50-day average (9.2% over) and its 200-day (9.1% over), though the 50-day is still below the 200-day; RSI 61, neither stretched nor washed out; momentum turned down today (MACD crossed its signal line).

## Movers that still need a reason (top five each way, 5% or more)
- EGX WATP (Modern Co. for Water Proofing) +645.3%; EGX ASCM (ASEC Co. for Mining) +19.1%; EGX AFDI (Alahly For Development & Investment) +12.8%; EGX GIHD (Gharbia Islamic Housing Development) +9.5%; EGX AIDC (Arabia for Investment and Development) +9.4%; EGX INFI (Ismailia National Food Industries) -5.5%; EGX LCSW (Lecico Egypt) -5.2%; US BE (Bloom Energy) +18.0%; US ANT (Anthropic, PBC) +15.9%; US VSAT (ViaSat) +14.3%; US NET (Cloudflare) +11.8%; US STX (Seagate Technology Holdings PLC) +10.6%; US DKS (Dick's Sporting Goods) -8.4%; US UTHR (United Therapeutics) -7.3%; US LULU (lululemon athletica inc) -6.4%; US LVS (Las Vegas Sands) -5.8%; US LOGI (Logitech International S.A) -5.8%

Leads for them (open before using; never guess a reason):
```
EGX: Mubasher's list failed (HTTP Error 401: Unauthorized); reading the session from TradingView
EGX: 2026-11-30 (TradingView's closes; Mubasher's list refused), 205 stocks
EGX week and month: EGX stocks trading at least EGP 1m a day on average (201)
US: 2026-11-30, 842 companies
US week and month: US companies worth $10bn or more (842)
EGX30 heatmap: 2026-11-30, 31 members
US heatmap: 2026-11-30, 100 members
Market values: 39 of 39 updated

# EGX 2026-11-30
## WATP +645.3%  Modern Co. for Water Proofing
- no headlines found
## ASCM +19.1%  ASEC Co. for Mining
- no headlines found
## AFDI +12.8%  Alahly For Development & Investment
- no headlines found
## GIHD +9.5%  Gharbia Islamic Housing Development
- no headlines found
## AIDC +9.4%  Arabia for Investment and Development
- no headlines found
## INFI -5.5%  Ismailia National Food Industries
- no headlines found
## LCSW -5.2%  Lecico Egypt
- no headlines found
## GRCA -3.2%  Grand Investment Capital
- Sun 29 Nov | آراب فاينانس | Grand Investment Capital’s consolidated profits leap 95.3% YoY in Q1 2025
  https://arabfinance.com/en/news/25593
## CRST -3.0%  Creast mark For Contracting
- Mon 30 Nov | آراب فاينانس | Creast Mark for Contracting swings to profits in Q1 2025
  https://arabfinance.com/en/news/25545
## ACAP -2.5%  A Capital Holding
- Sun 29 Nov | GuruFocus | Stock List: Research Stocks from Around the World
  https://www.gurufocus.com/stocks?search=OC&page=16&_r=1793664000000

# US 2026-11-30
## BE +18.0%  Bloom Energy
- Tue 01 Dec | MarketBeat | Bloom Energy Corporation (NYSE:BE) Stock Has Consensus Target Price of $272.75 According to Brokerages
  https://www.marketbeat.com/instant-alerts/consensus-bloom-energy-corporation-nyse-be-stock-has-consensus-target-price-of-27275-according-to-brokerages-2026-12-01/
  > Bloom Energy Corporation (NYSE:BE) Stock Has Consensus Target Price of $272.75 According to Brokerages - Analysts broadly rate Bloom Energy “Moderate Buy”: Of 25 covering brokerages, 13 recommend buying and 12 recommend holding; the average 12-month price target is $272.75.
- Tue 01 Dec | NDTV Profit | MTAR Technologies Breaks Silence On SpaceX-Bloom Energy Deal After 20% Stock Surge. Here's What It Said
  https://www.ndtvprofit.com/markets/mtar-technologies-clarifies-issues-clarification-on-bse-nse-spacex-bloom-energy-deal-after-20-percent-share-price-rally-sensex-today-12400618
  (page: did not load (403))
- Tue 01 Dec | Sahi | MTAR Technologies Denies Involvement In SpaceX-Bloom Energy Deal
  https://www.sahi.com/news/mtar-technologies-denies-involvement-in-spacex-bloom-energy-deal
  > MTAR Technologies Denies Involvement In SpaceX-Bloom Energy Deal MTAR Technologies clarified that it is not involved in any SpaceX-Bloom Energy transaction, counteracting speculative market reports. Market snapshot: MTAR Technologies has officially denied any involvement in reported deal activity between SpaceX and Bloom Energy.
- Tue 01 Dec | Business Upturn | MTAR Technologies share price: company denies role in SpaceX Bloom Energy deal
  https://businessupturn.com/finance/stock-market/mtar-technologies-clarifies-it-is-not-involved-in-reported-spacex-and-bloom-energy-deal-after-shares-rally-over-19/
  > MTAR Technologies Ltd has clarified that it is not involved in the reported SpaceX and Bloom Energy deal, after its shares rallied more than 19% in early trade on Tuesday 1 December 2026.
## ANT +15.9%  Anthropic, PBC
- Tue 01 Dec | Yahoo Finance Singapore | Anthropic, PBC Class A Common Stock (ANT) stock price, news, quote and history
  https://sg.finance.yahoo.com/quote/ANT/
  > - Previous close  91.88 - Bid 105.61 x 600 - Ask 108.36 x 100 - Day's range  95.66 - 108.99 - 52-week range  73.85 - 115.10 - Market cap (intra-day)  1.423T - Beta (5Y monthly) -- - EPS (TTM)  -9.49 - Forward dividend & yield -- (0.00%)
- Tue 01 Dec | Benzinga | Jim Cramer Says Anthropic, Not Nvidia, Is ‘the Key to this Market’: ANT Stock Jumps Nearly 16% After Rocky IPO Start
  https://www.benzinga.com/markets/tech/26/11/63732290/jim-cramer-anthropic-stock-key-to-this-market-ipo-rebound
  (page: did not load (403))
- Mon 30 Nov | Yahoo Finance UK | Anthropic, PBC (ANT) stock price, news, quote and history
  https://uk.finance.yahoo.com/quote/ANT/
  > - Previous close  91.88 - Bid 105.61 x 600 - Ask 108.36 x 100 - Day's range  95.66 - 108.99 - 52-week range  73.85 - 115.10 - Market cap (intra-day)  1.423T - Beta (5Y monthly) -- - EPS (TTM)  -9.49 - Forward dividend & yield -- (0.00%)
- Mon 30 Nov | New York Post | Anthropic, Tesla shares rise as tech stocks continue strong comeback
  https://nypost.com/2026/11/30/business/anthropic-tesla-shares-rise-as-tech-stocks-continue-strong-comeback/
## VSAT +14.3%  ViaSat
- Mon 30 Nov | marketscreener.com | ViaSat Shares Rise After Barclays Upgrade
  https://www.marketscreener.com/news/viasat-shares-rise-after-barclays-upgrade-ce7851ded089ff24
  (page: did not load (403))
- Mon 30 Nov | Investing.com | Why is ViaSat stock surging today?
  https://www.investing.com/news/stock-market-news/why-is-viasat-stock-surging-today-93CH-5056521
  (page: did not load (403))
- Mon 30 Nov | Yahoo! Finance Canada | ViaSat, Inc. (VSAT) Stock Forecasts
  https://ca.finance.yahoo.com/research/reports/ARGUS_4336_QuantitativeReport_1795564800000
  (page: only 4 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## NET +11.8%  Cloudflare
- Tue 01 Dec | Yahoo Finance | Cloudflare (NET) is Turning AI Worries Into a Winning Trade
  https://finance.yahoo.com/technology/ai/articles/cloudflare-net-turning-ai-worries-023738534.html
  > (NYSE:NET) is one of the 10 Stocks Delivering Eye-Popping Gains.
- Tue 01 Dec | Yahoo! Finance Canada | Cloudflare, Inc. (NET) Stock Price, News, Quote & History
  https://ca.finance.yahoo.com/quote/NET/
  > operates as a cloud services provider that delivers a range of services to businesses worldwide.
- Mon 30 Nov | GuruFocus | Cloudflare (NET) Stock Looks Significantly Overvalued: A Full Intrinsic Value Analysis
  https://www.gurufocus.com/news/9230749/cloudflare-net-stock-looks-significantly-overvalued-a-full-intrinsic-value-analysis
  (page: did not load (403))
- Mon 30 Nov | Yahoo Finance | TD Cowen Names Cloudflare (NET) a Top Pick for 2027 Despite Premium Valuation
  https://finance.yahoo.com/markets/stocks/articles/td-cowen-names-cloudflare-net-214641210.html
  > We just published our list of Billionaire Steve Cohen's 10 Biggest New Buys for 2027 and Cloudflare, Inc. (NYSE:NET) ranked 9th on this list.
## STX +10.6%  Seagate Technology Holdings PLC
- Tue 01 Dec | Yahoo Finance | Seagate (STX) Is Giving Investors Another Reason to Cheer
  https://finance.yahoo.com/markets/stocks/articles/seagate-stx-giving-investors-another-022333123.html
  > Seagate Technology Holdings (NASDAQ:STX) is one of the 10 Stocks Delivering Eye-Popping Gains. Seagate Technology grew its share price by 10.58 percent on Monday to end at $563.59 apiece, as investor sentiment was bolstered by its addition to Morgan Stanley's buy list.
- Mon 30 Nov | Yahoo Finance | Seagate Technology Holdings (STX) is Officially the #19 Stock Among Hedge Funds
  https://finance.yahoo.com/markets/stocks/articles/seagate-technology-holdings-stx-officially-224835173.html
  > We just published our quarterly rankings of the 30 Most Popular Stocks Among Hedge Funds and Seagate Technology Holdings (STX) ranks #19. Crushing the stock market consistently is the ultimate challenge in investing. Yet most investors completely overlook the powerhouse data we have been sharing on Insider Monkey since 2010.
- Mon 30 Nov | GuruFocus | Seagate Technology Holdings PLC (STX) Stock Up 10.6% but GF Value Says Overvalued -- GF Score: 81/100
  https://www.gurufocus.com/news/9230699/seagate-technology-holdings-plc-stx-stock-up-106-but-gf-value-says-overvalued-gf-score-81100
  (page: did not load (403))
- Mon 30 Nov | TradingKey | Seagate Technology Holdings PLC Stock (STX) Moved Up by 9.24% on Nov 30: What Investors Need To Know
  https://www.tradingkey.com/news/market-movers/262328229-market-movers-stx-20261130
  > Seagate Technology Holdings PLC Stock (STX) Moved Up by 9.24% on Nov 30: What Investors Need To Know Seagate Technology Holdings PLC (STX) moved up by 9.24%. The Technology Equipment sector is up by 1.47%.
## DKS -8.4%  Dick's Sporting Goods
- Tue 01 Dec | GuruFocus | Dick's Sporting Goods Inc (DKS) Stock Down 8.4% -- Now Undervalued? GF Score: 87/100
  https://www.gurufocus.com/news/9230926/dicks-sporting-goods-inc-dks-stock-down-84-now-undervalued-gf-score-87100
  (page: did not load (403))
- Mon 30 Nov | kalkine.ca | Why Are Retail and Consumer Stocks Dropping Today? Dick's Sporting Goods (NYSE:DKS) and Bath & Body Works (NYSE:BBWI) Head the Decliners List
  https://kalkine.ca/news/general-news/why-are-retail-and-consumer-stocks-dropping-today-dicks-sporting-goods-nysedks-and-bath-body-works-nysebbwi-head-the-decliners-list
  (page: did not load (403))
- Mon 30 Nov | kalkine.com | Why Are Retail and Consumer Stocks Slipping Today? Bath & Body Works (NYSE:BBWI) and Dick's Sporting Goods (NYSE:DKS) Lead the Pullback
  https://kalkine.com/news/general-news/why-are-retail-and-consumer-stocks-slipping-today-bath-body-works-nysebbwi-and-dicks-sporting-goods-nysedks-lead-the-pullback
  > - Bath & Body Works shares are trading down 8.11% at $18.81. - Dick's Sporting Goods trades down 7.57% at $151.97 after raising its full-year EPS outlook. - RH guided fourth-quarter Revenue growth to a range of 16.1% to 21.2%. [Figures on the page: consolidated; one quarter. Check which one each figure is.]
- Mon 30 Nov | kalkine.ca | Dick's Sporting Goods (NYSE:DKS) Falls 8% as Foot Locker Boosts Revenue, Margins Thin and Full-Year Outlook Rises
  https://kalkine.ca/news/retail/dicks-sporting-goods-nysedks-falls-8-as-foot-locker-boosts-revenue-margins-thin-and-full-year-outlook-rises
  (page: did not load (403))
## UTHR -7.3%  United Therapeutics
- Mon 30 Nov | GuruFocus | United Therapeutics Corp (UTHR) Shares Fall 7.3% -- GF Value Says Still Overvalued
  https://www.gurufocus.com/news/9230897/united-therapeutics-corp-uthr-shares-fall-73-gf-value-says-still-overvalued
  (page: did not load (403))
- Mon 30 Nov | GuruFocus | United Therapeutics (UTHR) Valuation Check: Is the Stock Modestly Overvalued?
  https://www.gurufocus.com/news/9230819/united-therapeutics-uthr-valuation-check-is-the-stock-modestly-overvalued
  (page: did not load (403))
- Mon 30 Nov | The Business Journals | United Therapeutics seeks extension for Silver Spring organ manufacturing facility
  https://www.bizjournals.com/washington/news/2026/11/30/united-therapeutics-silver-spring-organs.html
  (page: did not load (403))
- Mon 30 Nov | Quiver Quantitative | Why United Therapeutics (UTHR) Stock Is Down Today
  https://www.quiverquant.com/news/Why+United+Therapeutics+(UTHR)+Stock+Is+Down+Today
  > United Therapeutics (UTHR) is down 4.8% today. Here is some analysis on what might have caused this price movement. United Therapeutics Investor Relations, SEC, AP News $UTHR insiders have traded $UTHR stock on the open market 1530 times in the past 6 months.
## LULU -6.4%  lululemon athletica inc
- Tue 01 Dec | Seeking Alpha | lululemon: Split At The Seams - Sell
  https://seekingalpha.com/article/4973323-lululemon-split-at-the-seams-sell
  (page: did not load (403))
- Mon 30 Nov | MarketWatch | lululemon athletica inc. stock underperforms Monday when compared to competitors
  https://www.marketwatch.com/data-news/lululemon-athletica-inc-stock-underperforms-monday-when-compared-to-competitors-e3ac409d-33e5b6f8e922
  (page: did not load (401))
- Mon 30 Nov | MarketBeat | lululemon athletica (NASDAQ:LULU) Stock Price Down 5.8% - What's Next?
```

## Results to record (results_due.py)
- No new results waiting: every desk stock that reported in the period is recorded.
- lastResults written but set_results.py not run, so the P/E is still on the old quarter: TMGH, PHDC, SWDY, FWRY, HRHO, JUFO, ALCN, MFPC, EAST, EFIH, AMOC, SKPC, EFID.
- Already recorded: WMT, COMI, ABUK, ETEL, ORAS, EMFD, BQDC, EGAL.

## Coming up (seven days)
- 2026-12-02 ALCN results (expected)  <- write its preview
- 2026-12-02 EGAL results (expected)  <- write its preview
- 2026-12-02 EMFD results (expected)  <- write its preview
- 2026-12-02 NVDA dividend
- 2026-12-02 SKPC results (expected)  <- write its preview
- 2026-12-07 GOOGL dividend

## Views
- judged wrong with no lesson yet: Telecom Egypt holds its ground into MSCI's November 30 inclusion  <- write its `lesson`
- judged right with no lesson yet: Gas rationing keeps fertilizer stocks under pressure through November  <- write its `lesson`
    2026-11-12-etel-msci: on track -> wrong  (Judged on its date: Telecom Egypt at 134 from 135.01 (-0.7%).)
    2026-11-04-fert-gas: on track -> right  (Judged on its date: Abu Qir Fertilizers at 72 from 77.71 (-7.3%).)

## Fair value
- Changed since the last run: ADIB +32% -> +23% (medium -> high); SCEM +17% -> +18% (medium -> high); TMGH new at +0%.
- Figures to check before trusting (a P/E under 3 or upside above 80%): AMOC (P/E 4.5, +100%).
- In the ten cheapest or dearest with no note: ORWE, EMFD, EAST, MCQE, MTIE, PRDC, RAYA, AMIA, BINV.

## Due today
- Nothing beyond the daily steps.

## News leads by stock (stock_news.py; all leads for stocks that moved 2% or more, three for the rest)
News leads for the last 2 days, 2026-12-01. Open each story before using it.
## COMI  (8 leads)
- Mon 30 Nov | ايكونومي بلس | 4 بنوك تقدم حسابات توفير دولارية.. "التجاري الدولي" في الصدارة بعائد 3.5%
  https://economyplusme.com/ar/news/34548
  > 4 بنوك تقدم حسابات توفير دولارية.. "التجاري الدولي" في الصدارة بعائد 3.5% تتنوع أسعار العائد لفتح الحسابات بين البنوك، إذ تصل معدلات الفائدة السنوية إلى 3.5% في البنك التجاري الدولي CIB، مقابل 3% في بنك القاهرة، و2.75% في البنك الأهلي الكويتي – مصر، و1.05% في بنك SAIB. التجاري الدولي: عائد تصاعدي حسب الرصيد
- Mon 30 Nov | التعمير | بروتوكول تعاون بين المؤسسة العلاجية ومؤسسة البنك التجاري الدولي لعلاج أطفال أمراض القلب الخلقية
  https://eltaameer.com/archives/487850
  > شهد الدكتور خالد عبدالغفار، وزير الصحة والسكان، توقيع بروتوكول تعاون بين المؤسسة العلاجية ومؤسسة البنك التجاري الدولي، يستهدف دعم علاج الأطفال المصابين بأمراض القلب الخلقية باستخدام تقنيات القسطرة القلبية، إلى جانب تعزيز برامج الكشف المبكر والتشخيص، بما يسهم في تحسين فرص العلاج والحد من مضاعفات هذه الأمراض.
- Mon 30 Nov | https://www.youlyou.com/ | الصحة والبنك التجاري الدولي يطلقان مبادرة لعلاج أطفال أمراض القلب الخلقية بالقسطرة
  https://www.youlyou.com/106559
  > - توقيع بروتوكول بين الصحة والبنك التجاري الدولي لعلاج الأطفال المصابين بالأمراض الخلقية القلبية - فحص 2000 طفل سنويًا وتوفير 200 مستلزم طبي لعمليات القسطرة القلبية للأطفال.
## TMGH  (8 leads)
- Mon 30 Nov | Dailynewsegypt | TMG wins first Tax Excellence Card in Egypt
  https://dailynewsegypt.com/2026/11/30/tmg-wins-first-tax-excellence-card-in-egypt/
  > Talaat Moustafa Group (TMG) has ranked first in the large taxpayers category, topping the list of companies and institutions operating in the Egyptian market. It also received the “Excellence Card,” becoming the first company in Egypt to earn the distinction, in recognition of its voluntary tax compliance and full commitment to meeting its tax obligations.
- Mon 30 Nov | CNN الاقتصادية | بورصة مصر.. «التجاري الدولي» يتصدر قائمة المكاسب السوقية.. و«طلعت مصطفى» الأعلى ارتفاعاً
  https://cnnbusinessarabic.com/finance-markets/1153700/بورصة-مصر-التجاري-الدولي-يتصدر-قائمة-المكاسب-السوقية-وطلعت-مصطفى-الأعلى-ارتفاعا
  > تصدر البنك التجاري الدولي (CIB) قائمة أكبر الشركات المدرجة في البورصة المصرية من حيث القيمة السوقية، بقيمة بلغت 426.66 مليار جنيه، متقدماً بفارق كبير على شركة السويدي إليكتريك التي جاءت في المركز الثاني بقيمة 250.95 مليار جنيه، وفق بيانات الماسح.
- Mon 30 Nov | Masrawy | طلعت مصطفى في المركز الأول لكبار الممولين.. وأول شركة مصرية تفوز بكارت التميز لالتزامها الضريبي الطوعي
  https://www.masrawy.com/news/news_economy/details/2026/11/30/3086981/طلعت-مصطفى-في-المركز-الأول-لكبار-الممولين-وأول-شركة-مصرية-تفوز-بكارت-التميز-لالتزامها-الضريبي-الطوعي-?amp
  > طلعت مصطفى في المركز الأول لكبار الممولين.. وأول شركة مصرية تفوز بكارت التميز لالتزامها الضريبي الطوعي
- Mon 30 Nov | Investing.com | البورصة المصرية تغلق مرتفعة 1.5% فوق 51,500 نقطة بدعم طلعت مصطفى والشرقية للدخان
  https://sa.investing.com/news/stock-market-news/article-3455838
  (page: did not load (403))
- Mon 30 Nov | اليوم السابع | للعام الثاني على التوالي.. مجموعة طلعت مصطفى تحصد المركز الأول بين كبار الممولين وتحصل على كارت التميز الضريبي
  https://m.youm7.com/amp/2026/11/30/للعام-الثاني-على-التوالي-مجموعة-طلعت-مصطفى-تحصد-المركز-الأول/7637488
- Sun 29 Nov | بوابة الاقتصاد | تفاصيل التعاون بين هندسة الجامعة المصرية الروسية ومجموعة طلعت مصطفى
  https://economygates.com/تفاصيل-التعاون-بين-هندسة-الجامعة-المص/
- Sun 29 Nov | مانكيش نت | تكريم طلعت مصطفى في مؤتمر شكرا 2 يؤكد التزام المجموعة الضريبي
  https://mangish.net/تكريم-طلعت-مصطفى-في-مؤتمر-شكرا-2-يؤكد-ال/
- Sun 29 Nov | الجريدة العقارية | طلعت مصطفى: التكريم للعام الثاني في مؤتمر «شكرا 2» يعكس التزام المجموعة الكامل بالتشريعات الضريبية
  https://www.aleqaria.com.eg/post/details/360096/طلعت-مصطفى-84132
## ETEL  (8 leads)
- Tue 01 Dec | عالم التقنية | المصرية للاتصالات "WE" تلغي خاصية التجديد المبكر لباقة الإنترنت الأرضي 100 جيجابايت
  https://www.tech-wd.com/wd/2026/12/01/المصرية-للاتصالات-we-تلغي-خاصية-التجدي/
  > حجبت الشركة المصرية للاتصالات “WE” خاصية التجديد المبكر لباقة الإنترنت الأرضي سعة 100 جيجابايت، حيث أصبح على المشتركين شراء سعات إضافية في حال نفاد الباقة الأساسية قبل موعد التجديد الشهري.
- Mon 30 Nov | برس بي | عقوبات داخل المصرية للاتصالات بعد الخسارة أمام تيم فى دورى المحترفين
  https://arabic.pressbee.net/show11154611.html?title=عقوبات-داخل-المصرية-للاتصالات-بعد-الخسارة-أمام-تيم-فى-دورى-المحتر
  > مشاهدة عقوبات داخل المصرية للاتصالات بعد الخسارة أمام تيم فى دورى المحترفين
- Mon 30 Nov | شبكة تواصل الإخبارية | شكاوى ضد المصرية للاتصالات من بعض العملاء بسبب حجب التجديد المبكر لباقة 100 جيجا
  https://twaslnews1.twaslnews.com/8563808/
  (page: did not load (403))
- Mon 30 Nov | جريدة البورصة | صفقات المصرية للاتصالات والشرقية للدخان ترفع تداولات البورصة إلى مستوى تاريخي
  https://alborsaanews.com/2026/11/30/2010248
  > دفعت تنفيذات كبيرة على سهمي المصرية للاتصالات والشرقية للدخان قيم التداول بالبورصة المصرية إلى مستوى تاريخي، بعدما استحوذ السهمان على تعاملات بقيمة إجمالية بلغت نحو 7 مليارات جنيه، بواقع 4.6 مليار جنيه للمصرية للاتصالات و2.4 مليار جنيه للشرقية للدخان، لتسجل السوق تداولات إجمالية بلغت 17.9 مليار جنيه خلال جلسة الإثنين.
- Mon 30 Nov | آراب فاينانس | المصرية للاتصالات وهواوي تتعاونان لتنفيذ أول تجربة للنطاق العريض 50 GPON بنجاح في أفريقيا
  https://www.arabfinance.com/ar/news/12267
- Mon 30 Nov | آراب فاينانس | المصرية للاتصالات تربط نظام الكابل البحري ميدوسا بالبحر الأحمر عبر الأراضي المصرية
  https://www.arabfinance.com/ar/news/7958
- Mon 30 Nov | آراب فاينانس | Telecom Egypt, Zain Omantel International to build digital corridor
  https://arabfinance.com/en/news/10965
- Mon 30 Nov | آراب فاينانس | Telecom Egypt to distribute EGP 1.5/share dividend for 2023 in April
  https://arabfinance.com/en/news/13728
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
- Mon 30 Nov | جريدة أخبار اليوم الجزائرية | كورتل يستقبل وفدا عن السويدي إليكتريك
  https://www.akhbarelyoum.dz/ar/200243/200300/347940-0
  > كورتل يستقبل وفدا عن  السويدي إليكتريك استقبل وزير الصناعة  فريد كورتل  يوم الأحد بالجزائر العاصمة  وفدا عن شركة  السويدي إليكتريك الجزائر  برئاسة مديرها العام  مصطفى عوض الحلواني  حسبما أفاد به بيان للوزارة.
- Mon 30 Nov | التعمير | تحالف «السويدي إليكتريك» يتعاقد على تنفيذ محطة «سميسمة-8» في قطر بقيمة 500 مليون ريال
  https://eltaameer.com/archives/487821
  > تعاقد تحالف شركة السويدي إليكتريك لحلول الطاقة وشركة السويدي للكابلات قطر مع المؤسسة العامة القطرية للكهرباء والماء «كهرماء»، لتنفيذ محطة محولات «سميسمة-8» بجهود 400/132/11 كيلوفولت، بقيمة تتجاوز 500 مليون ريال قطري، وذلك بنظام تسليم المفتاح، ضمن أعمال الهندسة والتوريد والإنشاء (EPC).
- Mon 30 Nov | أموال الغد | تحالف السويدي إليكتريك والسويدي للكابلات قطر يتعاقدان لإنشاء محطة محولات بقيمة 500 مليون ريال
  https://amwalalghad.com/2026/11/30/تحالف-السويدي-إليكتريك-والسويدي-للكا/
  > وقع تحالف شركة السويدي إليكتريك لحلول الطاقه وشركة السويدي للكابلات قطر عقدًا بنظام تسليم المفتاح لأعمال الهندسة والتوريد والإنشاء (EPC)، بقيمة تتجاوز 500 مليون ريال قطري، مع المؤسسة العامة القطرية للكهرباء والماء “كهرماء”، لتنفيذ محطة محولات “سميسمة-8” بجهود 400/132/11 كيلوفولت.
## ORAS  (8 leads)
- Mon 30 Nov | آراب فاينانس | Orascom Construction lists 97.2M new shares on ADX, EGX following OCI combination
  https://arabfinance.com/en/news/newdetails/orascom-construction-lists-97-2m-new-shares-on-adx-egx-following-oci-combination?id=50315
  (page: only 15 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Mon 30 Nov | آراب فاينانس | Orascom Construction’s consolidated profit sinks 84.74% YoY in H1
  https://arabfinance.com/en/news/17847
  (page: only 12 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Mon 30 Nov | شبكة تواصل الإخبارية | أوراسكوم كونستراكشون تعلن بدء تداول الأسهم الجديدة ببورصتي أبوظبي ومصر
  https://twaslnews1.twaslnews.com/8543670/
  (page: did not load (403))
## FWRY  (4 leads)
- Mon 30 Nov | آراب فاينانس | تنفيذ صفقة على أسهم فوري بـ 302.4 ألف جنيه
  https://arabfinance.com/ar/news/26121
  (page: only 12 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Mon 30 Nov | https://www.youlyou.com/ | القلعة وفوري يتصدران مشتريات كبار المساهمين بالبورصة بإجمالي 2.1 مليون سهم
  https://www.youlyou.com/106076
  > 1- القلعة للاستثمارات المالية تسجل شراء مليوني سهم عبر مجموعة مرتبطة بأحد الداخليين 2- فوري لتكنولوجيا البنوك والمدفوعات الإلكترونية تسجل شراء 100 ألف سهم عبر مجموعة مرتبطة بأحد الداخليين 3- إجمالي مشتريات المجموعات المرتبطة بالداخليين في الشركتين يبلغ 2.1 مليون سهم 4- كوبر للاستثمار التجاري والتطوير العقاري تتصدر عمليات البيع بكمية 10 ملايين سهم
- Sun 29 Nov | https://www.youlyou.com/ | أشرف صبري: التحول لمجتمع غير نقدي في مصر يحتاج سنوات طويلة.. وفوري تتوسع في الإقراض والادخار
  https://www.youlyou.com/105753
  > قال أشرف صبري الرئيس التنفيذي لشركة فوري لتكنولوجيا المدفوعات المالية، إن انتشار المدفوعات الإلكترونية أسهم في تغيير سلوك المستهلكين في السوق المصرية، مع تزايد إقبال الأفراد على استخدام البطاقات ووسائل الدفع الرقمية، بالتزامن مع ارتفاع استعداد التجار لقبول المعاملات الإلكترونية.
- Sun 29 Nov | الجريدة العقارية | خصم فوري 10% من Amazon لحاملي بطاقات بنك ABC مصر الائتمانية.. اعرف التفاصيل
  https://www.aleqaria.com.eg/post/details/360073/خصم-فوري-10-من-amazon-لحاملي-بطاقات-بنك-abc-مصر-الائتمانية..-اعرف-التفاصيل
  > أعلن بنك ABC مصر عن عرض ترويجي جديد يتيح لحاملي بطاقات Visa الائتمانية الصادرة عنه الحصول على خصم فوري يصل إلى 10% عند التسوق والشراء من موقع Amazon، في إطار العروض والمزايا التي يقدمها البنك لتشجيع العملاء على استخدام بطاقاتهم في عمليات الشراء الإلكتروني.
## ABUK  (1 leads)
- Mon 30 Nov | آراب فاينانس | Abu Qir Fertilizers resumes operations after receiving feed-in gases
  https://arabfinance.com/en/news/16055
  (page: only 12 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## HRHO  (8 leads)
- Mon 30 Nov | بوابة التكنولوجيا المالية | «هيرميس» تتوقع ارتفاع سهم «حالاً» بنسبة 66% إلى 34.7 جنيه
  https://fintechgate.net/258894
  > 48.1 مليار جنيه محفظة التمويلات «هيرميس» تتوقع ارتفاع سهم «حالاً» بنسبة 66% إلى 34.7 جنيه توقع قطاع البحوث في إي إف جي هيرميس (EFG Hermes Research) ارتفاع سعر سهم شركة إم إن تي – حالاً، المدرجة بالبورصة المصرية، بنسبة 66% ليبلغ 34.7 جنيه للسهم، مقابل سعر إغلاق مرجعي يبلغ نحو 20.9 جنيه.
- Mon 30 Nov | آراب فاينانس | EFG Hermes ONE unveils rebranded trading platform
  https://arabfinance.com/en/news/16984
  (page: only 10 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Mon 30 Nov | TradingView | إي.إف.جي هيرميس تبدأ تغطية إم.إن.تي-حالا بتوصية "شراء" وسعر مستهدف 34.7 جنيه
  https://www.tradingview.com/news/reuters.com,2026:newsml_L6N47B0UU:0/
  (page: only 18 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## CLHO  (1 leads)
- Sun 29 Nov | ad-hoc-news.de | Cleopatra Hospital Company stock faces delay in September filing
  https://www.ad-hoc-news.de/boerse/news/nebenwerte/cleopatra-hospital-company-stock-faces-delay-in-september-filing/70567681
  > Cleopatra Hospital Company stock faces a delay in the company's financial statements for the period ended September 30, 2026. The Egyptian Exchange published the company release on November 18, 2026. The exchange said Cleopatra Hospital Company submitted a release on the reasons for missing the scheduled deadline for its financial statements.
## MFPC  (4 leads)
- Mon 30 Nov | آراب فاينانس | MOPCO discloses dividend payout date for 2023
  https://arabfinance.com/en/news/13158
  (page: only 10 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Mon 30 Nov | آراب فاينانس | MOPCO logs 113.67% YoY higher consolidated profits in H1
  https://arabfinance.com/en/news/17360
  (page: only 12 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Mon 30 Nov | آراب فاينانس | موبكو تحقق 9.9 مليار جنيه أرباحًا بنهاية يونيو 2026
  https://arabfinance.com/ar/news/newdetails/موبكو-تحقق-9و9-مليار-جنيه-أرباحًا-بنهاية-يونيو-2026
  (page: only 12 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Mon 30 Nov | Mubasher | مباشر | بارتفاع يتجاوز 2%.. سهم "موبكو" يتصدر سيولة البورصة
  https://www.mubasher.info/news/21590236/بارتفاع-يتجاوز-2-سهم-موبكو-يتصدر-سيولة-البورصة
  > القاهرة - مباشر: تصدر سهم مصر لإنتاج الأسمدة - موبكو أسهم البورصة المصرية من حيث قيمة التداول خلال جلسة اليوم الاثنين. وبحلول الساعة 12 مساءً بتوقيت القاهرة قفز سهم الشركة 2.2% عند سعر 37.69 جنيه، مستقطباً سيولة بقيمة 411.7 مليون جنيه، بحجم تداول 11.16 مليون سهم.
## EAST  (6 leads)
- Mon 30 Nov | آراب فاينانس | تنفيذ صفقة حجم كبير على أسهم إيسترن كومباني بـ 500 مليون جنيه
  https://www.arabfinance.com/ar/news/19756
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
## EMFD  (2 leads)
- Tue 01 Dec | آراب فاينانس | Emaar Misr’s EGM OKs acquiring stakes in Albro North Coast, Skytower
  https://arabfinance.com/en/news/16631
  (page: only 14 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Mon 30 Nov | آراب فاينانس | إعمار مصر تُقر زيادة رأس المال للاستحواذ على البرو نورث كوست
  https://www.arabfinance.com/ar/news/21531
  (page: only 14 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## BQDC  (8 leads)
- Mon 30 Nov | المصري اليوم | بنك القاهرة يصدر شهادة ثلاثية جديدة
  https://www.almasryalyoum.com/tag/2760279
  (page: only 25 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Mon 30 Nov | شبكة تواصل الإخبارية | شهادات بنك القاهرة الجديدة 2026.. عائد يصل إلى 19.75% سنويًا وتفاصيل الحد الأدنى
  https://twaslnews1.twaslnews.com/8569464/
  (page: did not load (403))
- Mon 30 Nov | المصري اليوم | بنك القاهرة يرفع العائد على الحساب الجاري ذي العائد اليومي إلى 17.5%
  https://www.almasryalyoum.com/news/details/4424865
  > بنك القاهرة يرفع العائد على الحساب الجاري ذي العائد اليومي إلى 17.5% أعلن بنك القاهرة رفع أسعار الفائدة على الحساب الجاري ذي العائد اليومي بالجنيه المصري، ليصل أعلى عائد إلى 17.5%سنويًا، مع احتساب العائد وإضافته يوميًا على أساس رصيد الإغلاق. - الحد الأدنى لفتح الحساب: 100 ألف جنيه.
## EGAL  (3 leads)
- Mon 30 Nov | آراب فاينانس | Egyptalum, Scatec's arm to build $650M solar plant for Nagaa Hammadi Complex
  https://www.arabfinance.com/en/news/26412
  (page: only 15 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Mon 30 Nov | آراب فاينانس | Egyptalum eyes EGP 3.5B net profit in FY2023/24
  https://arabfinance.com/en/news/1909
  (page: only 11 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Mon 30 Nov | ad-hoc-news.de | Egyptalum stock: Company files November financial statement
  https://www.ad-hoc-news.de/boerse/news/nebenwerte/egyptalum-stock-company-files-november-financial-statement/70567791
  > Egypt Aluminum published a company statement concerning its financial statements on November 19, 2026, according to the Egyptian Exchange. The filing places the company among the latest Egyptalum disclosures available for investors, although the listing does not reproduce financial figures.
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
- Mon 30 Nov | Investing.com | Sidi Kerir delays tighten prompt oil supply but broader impact hinges on pattern
  https://www.investing.com/news/commodities-news/sidi-kerir-delays-tighten-prompt-oil-supply-but-broader-impact-hinges-on-pattern-93CH-5056408
  (page: did not load (403))
- Mon 30 Nov | آراب فاينانس | سيدي كرير للبتروكيماويات تقرر توزيع 50 قرشاً للسهم نهاية ديسمبر
  https://arabfinance.com/ar/news/newdetails/سيدي-كرير-للبتروكيماويات-تقرر-توزيع-50-قرشاً-للسهم-نهاية-ديسمبر
  (page: only 13 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Mon 30 Nov | آراب فاينانس | Sidpec sees 1.4% YoY profit uptick in H1 2024
  https://arabfinance.com/en/news/16777
  (page: only 12 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## EFID  (2 leads)
- Sun 29 Nov | Wisevoter | IFC Lends Edita Up to $25 Million
  https://wisevoter.com/world/2026/11/29/ifc-loan-edita-food-iraq-expansion
  > IFC Lends Edita Up to $25 Million The loan will fund new production lines in Iraq and working capital for Edita's operations in Egypt. 29, 2026 in Corporate Finance Edita Food Industries SAE has taken a loan of up to $25 million from the International Finance Corporation. 27, and the deal was signed on Sept.
- Sun 29 Nov | Billionaires.Africa | Tycoon Hani Berzi's Edita gets $25m IFC loan for Iraq push
  https://www.billionaires.africa/2026/11/29/wealthy-egyptian-businessman-hani-berzi-borrows-25-million-to-double-iraq-snack-output/
  > Edita Food Industries SAE, the Egyptian snack maker founded and controlled by tycoon Hani Berzi, has taken a loan of up to $25 million from the International Finance Corporation to more than double its production capacity in Iraq. The World Bank lender's board approved the senior loan on Aug.
## AAPL  (8 leads)
- Tue 01 Dec | Investing.com | Apple COO Sabih Khan sells $38.8M in company stock
  https://www.investing.com/news/insider-trading-news/apple-coo-sabih-khan-sells-388m-in-company-stock-93CH-5057143
  (page: did not load (403))
- Mon 30 Nov | Yahoo Finance | Apple Inc. (AAPL) is Officially the #12 Stock Among Hedge Funds
  https://finance.yahoo.com/markets/stocks/articles/apple-inc-aapl-officially-12-224514330.html
  > We just published our quarterly rankings of the 30 Most Popular Stocks Among Hedge Funds and Apple Inc. Crushing the stock market consistently is the ultimate challenge in investing. Yet most investors completely overlook the powerhouse data we have been sharing on Insider Monkey since 2010.
- Mon 30 Nov | Traders Union | OpenAI lawsuit coincides as Apple stock price faces short-term support pressure
  https://tradersunion.com/news/stocks/show/4474409-apple-drops-1-03percent-to-usd354-83/
  (page: did not load (403))
## MSFT  (8 leads)
- Tue 01 Dec | Yahoo Finance | How Amazon, Alphabet, Microsoft, and Nvidia Stock Has Moved Since the Anthropic IPO
  https://finance.yahoo.com/markets/stocks/articles/amazon-alphabet-microsoft-nvidia-stock-032002877.html
  > Anthropic (NASDAQ:ANT) priced its initial public offering (IPO) on Nov. The stock began trading the next day, jumping above the offering price. If you look at the $83 price at which Anthropic was priced on Nov. 18, it is up roughly 10% by the end of trading on Nov.
- Tue 01 Dec | Crypto Briefing | Anthropic’s record IPO puts Amazon, Alphabet, Nvidia and Microsoft in the spotlight
  https://cryptobriefing.com/anthropic-ipo-amazon-alphabet-nvidia-microsoft/
  > The AI lab's $81.3 billion debut makes its big tech backers part of the story, as shareholders and as suppliers Anthropic is now a public company, and its listing set a record. The AI developer raised $81.3 billion in its initial public offering, the largest IPO in history, beating the previous record held by SpaceX.
- Tue 01 Dec | Kalkine Media | Will Microsoft (NASDAQ:MSFT) Win Back Trust With Its Code Red Effort?
  https://kalkinemedia.com/us/stocks/bluechip/will-microsoft-nasdaqmsft-win-back-trust-with-its-code-red-effort
  > - An internal Code Red programme aims to resolve global service incidents within an hour. - The push follows a lengthy outage that disrupted Outlook, Teams, Exchange Online and Copilot.
## NVDA  (8 leads)
- Tue 01 Dec | Moomoo | Nvidia Stock Still Worth Buying Despite Current Noise -- Market Talk
  https://www.moomoo.com/news/post/1006240852/nvidia-stock-still-worth-buying-despite-current-noise-market-talk
  (page: only 0 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Tue 01 Dec | Trefis | Rich In Nvidia? The Tax Is The Cheap Part
  https://www.trefis.com/stock/nvda/articles/629980/rich-in-nvidia-the-tax-is-the-cheap-part/2026-12-01
  > The Tax Is The Cheap Part Nvidia chief executive Jensen Huang faces Congress twice this week. He is scheduled to sit for a closed-door interview with House committees on Tuesday, Dec 1, and to testify at a public Senate Banking Committee hearing on Thursday, Dec 3.
- Tue 01 Dec | Yahoo Finance UK | £10,000 invested in Nvidia shares a fortnight ago is now worth…
  https://uk.finance.yahoo.com/news/10-000-invested-nvidia-shares-070000886.html
  > What a few weeks it's been for investors holding Nvidia (NASDAQ: NVDA) shares. The artificial intelligence (AI) chipmaker has lost its chief executive, watched its market value plummet, and subsequently welcomed back the man who helped turn it into one of the world's most valuable companies.
## AMZN  (8 leads)
- Tue 01 Dec | blockchain.news | Amazon (AMZN) Stock Price Prediction: Shares Hold Above Key Averages as Traders Weigh Momentum Reset and Analyst Upside
  https://blockchain.news/news/20261201-price-prediction-amzn-shares-hold-above-key-averages-as
  > Price action is holding, but not yet breaking out Amazon (AMZN) closed at $259.72, up 0.18% over the latest 24-hour window, with the session range stretching from $256.12 to $261.75.
- Tue 01 Dec | Mashable | Cyber Monday PS5 and PS5 Pro deals: Check deals at Amazon, Walmart, Target, and Best Buy
  https://mashable.com/tech/cyber-monday-best-ps5-live-deals-2026
  > If you are trying to get your hands on a PlayStation 5 right now, the real win is not a discount — it is simply finding one in stock at standard retail price.
- Tue 01 Dec | Benzinga | 'We Won't Let Amazon Play Us for Fools': Zohran Mamdani Takes Hardline Stand as Proposed New York City De
  https://www.benzinga.com/markets/tech/26/12/63733331/mamdanis-amazon-delivery-protection-act
  (page: did not load (403))
## GOOGL  (8 leads)
- Tue 01 Dec | Blockchain News | Alphabet (GOOGL) Stock Price Prediction: Rally meets resistance as momentum improves but volume lags
  https://blockchain.news/news/20261201-price-prediction-googl-rally-meets-resistance-as-momentum-improves
  > What the tape says right now Alphabet (Google) (GOOGL) is trying to extend a rebound, but the move is not yet clean. The stock sits at $294.86, above the 7-day and 20-day averages of $281.80 and $283.60, yet still under the 50-day moving average at $299.60 and the 200-day at $340.62.
- Tue 01 Dec | TradingView | GOOGL: Alphabet Stock Soars 7.4% as Wall Street Bets the AI Selloff Is Over
  https://www.tradingview.com/news/tradingview:1178bc5aa094b:0-googl-alphabet-stock-soars-7-4-as-wall-street-bets-the-ai-selloff-is-over/
  > GOOGL: Alphabet Stock Soars 7.4% as Wall Street Bets the AI Selloff Is Over - Alphabet shares surge 7.4% Morgan Stanley puts Google's parent on its list of top investment ideas as traders pile back into artificial intelligence stocks. But Alphabet's negative free cash flow remains the elephant in the room.
- Tue 01 Dec | NewsBytes | Sergey Brin overtakes Mark Zuckerberg after Alphabet stock surge
  https://www.newsbytesapp.com/news/business/sergey-brin-overtakes-mark-zuckerberg-after-alphabet-stock-surge/tldr
  (page: did not load (403))
- Tue 01 Dec | Gotrade | Google Stock (GOOGL) Rises 7.3% as AI Stocks Rebound (Nov 30)
  https://www.heygotrade.com/en/news/google-googl-stock-news-december-1-2026/
  > AI-powered contentSome parts of this article are powered by AI. - Alphabet (GOOGL) closed at $295.16 on November 30, 2026, up 7.35%, with volume 77.83% above average.
- Tue 01 Dec | The Globe and Mail | How Amazon, Alphabet, Microsoft, and Nvidia Stock Has Moved Since the Anthropic IPO
  https://www.theglobeandmail.com/investing/markets/stocks/NVDA/pressreleases/9068009/how-amazon-alphabet-microsoft-and-nvidia-stock-has-moved-since-the-anthropic-ipo/
- Tue 01 Dec | Investing.com India | Form 4 Alphabet Inc Class A: Ruth Porat (President and CIO) For: 25 November
  https://in.investing.com/news/stock-market-news/form-4-alphabet-inc-class-a-ruth-porat-president-and-cio-for-25-november-93CH-5731518
- Tue 01 Dec | Investing.com Canada | Form 4 Alphabet Inc Class A: Philipp Schindler (SVP, Chief Business Officer) For: 25 November
  https://ca.investing.com/news/stock-market-news/form-4-alphabet-inc-class-a-philipp-schindler-svp-chief-business-officer-for-25-november-93CH-4986785
- Tue 01 Dec | Investing.com Canada | Form 4 Alphabet Inc Class A: Marsida Saraci (VP, Chief Accounting Officer) For: 25 November
  https://ca.investing.com/news/stock-market-news/form-4-alphabet-inc-class-a-marsida-saraci-vp-chief-accounting-officer-for-25-november-93CH-4986776
## META  (8 leads)
- Tue 01 Dec | blockchain.news | Meta Platforms (META) Stock Price Prediction: Meta Holds Above Key Support as Analysts Reprice 2027 Spending Risk
  https://blockchain.news/news/20261201-price-prediction-meta-meta-holds-above-key-support-as
  > Price action: a mild pullback, not a breakdown Meta Platforms (META) is trading at $633.54 after a 0.85% decline over the last 24 hours, with the day’s range stretching from $623.11 to $643.00. That leaves META just above its $633.22 pivot, with immediate support at $623.43 and stronger support at $613.33.
- Tue 01 Dec | ad-hoc-news.de | Meta Platforms stock at EUR 580.45, up 0.58%
  https://www.ad-hoc-news.de/boerse/news/vorboerse/meta-platforms-stock-at-eur-580-45-up-0-58/70570942
  > Meta's investor site highlights Q3 2026 earnings materials. On Xetra, the stock closed at EUR 577.10 on Monday, November 30, 2026. - The site also links to Meta for Business and the Meta Ads Guide. Meta Platforms stock before Xetra
- Tue 01 Dec | Seeking Alpha | Louisiana goes all-in on data centers as Meta, AWS build big (AMZN:NASDAQ)
  https://seekingalpha.com/news/4677599-louisiana-goes-all-in-on-data-centers-as-meta-aws-build-big
  (page: did not load (403))
## TSLA  (8 leads)
- Tue 01 Dec | WSJ | SpaceX and Tesla Close In on Merger to Consolidate Musk’s Empire
  https://www.wsj.com/business/deals/spacex-and-tesla-close-in-on-merger-to-consolidate-musks-empire-3c294f3e
  (page: did not load (401))
- Tue 01 Dec | Fortune | A $4 trillion SpaceX-Tesla merger looms—with choreography to sidestep Elon Musk’s influence
  https://fortune.com/2026/12/01/tesla-spacex-merger-elon-musk-premium/
  > Tesla shareholders are set to meet in Austin on Thursday for their annual meeting, but the ballot doesn’t include the largest question hanging over the electric vehicle maker’s investors. What’s a fair deal for Tesla if and when SpaceX gives it a bear hug?
- Tue 01 Dec | TradingKey | Tesla Breaks Out of Its Triangle Above $410.60 After a 19.6% Run, With Thursday's Meeting Next
  https://www.tradingkey.com/analysis/stocks/us-stocks/262329047-tesla-breaks-out-triangle-410-60-19-6-percent-run-clsa-shareholder-meeting-december-1-2026-tradingkey
  > Tesla Breaks Out of Its Triangle Above $410.60 After a 19.6% Run, With Thursday's Meeting Next Tesla shares rose 3.43% to $413.73 on Monday, November 30, driven by CLSA upgrading the stock to Outperform with a $520 target amid expectations of a potential SpaceX merger.
- Tue 01 Dec | Benzinga | Tesla Investors May Not Get the SpaceX Merger Windfall They Expect, Warns Gary Black: ‘Massive Dilution’
  https://www.benzinga.com/markets/tech/26/11/63732995/tesla-investors-may-not-get-the-spacex-merger-windfall-they-expect-warns-gary-black-massive-dilution
  (page: did not load (403))
- Tue 01 Dec | Gotrade | SpaceX Stock (SPCX) Rises 3.2% on Reports of a Tesla Merger (Nov 30)
  https://www.heygotrade.com/en/news/spacex-spcx-stock-news-december-1-2026/
- Tue 01 Dec | Investor's Business Daily | Dow Jones Futures: Anthropic, Elon Musk-Led SpaceX, Tesla Rally; Nvidia's Jensen Huang Set To Testify
  https://www.investors.com/market-trend/stock-market-today/dow-jones-futures-anthropic-spacex-tesla-nvidia-jensen-huang/
- Tue 01 Dec | TradingKey | How Would a Tesla-SpaceX Merger Be Priced? Analysts Expect Offer Could Reach $500 a Share
  https://www.tradingkey.com/analysis/stocks/us-stocks/262328771-how-tesla-spacex-merger-priced-analysts-project-500-tradingkey
- Tue 01 Dec | FXEmpire | S&P500: Tesla Merger Reports and Chip Gains Put 200-Day Moving Average in Focus
  https://www.fxempire.com/forecasts/article/sp500-tesla-merger-reports-and-chip-gains-put-200-day-moving-average-in-focus-1648625
## JPM  (8 leads)
- Tue 01 Dec | Moomoo | Has the window for a U.S. stock rebound opened? JPMorgan technical strategy: Initial bullish signals emerge after oversold conditions and "capitulation selling," with the rebound potentially extending into 
  https://www.moomoo.com/news/post/1006211922/has-the-window-for-a-us-stock-rebound-opened-jpmorgan
  (page: only 0 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Tue 01 Dec | Bloomberg.com | JPMorgan Channels $10 Billion Into UK Defense in Security Push
  https://www.bloomberg.com/news/articles/2026-11-30/jpmorgan-channels-10-billion-into-uk-defense-in-security-push
  (page: did not load (403))
- Mon 30 Nov | Kalkine | JPMorgan Chase & Co. Cuts Paladin Energy Stake from 6.75% to 5.17%
  https://kalkine.com.au/news/announcements/jpmorgan-chase-co-cuts-paladin-energy-stake-from-675-to-517
  (page: did not load (403))
## XOM  (8 leads)
- Tue 01 Dec | Traders Union | ExxonMobil avoids Venezuela investment push as CEO strategy tests oil profit durability
  https://tradersunion.com/news/companies/show/4479623-exxonmobil-venezuela-oil-investment-strategy/
  (page: did not load (403))
- Mon 30 Nov | Investing.com Canada | Form 4 ExxonMobil Holdings Corporation: Jack P. Williams Jr (Senior Vice President) For: 30 November
  https://ca.investing.com/news/stock-market-news/form-4-exxonmobil-holdings-corporation-jack-p-williams-jr-senior-vice-president-for-30-november-93CH-4986602
  (page: did not load (403))
- Mon 30 Nov | Discovery Alert | PETRONAS Takes Over Vietnam’s Ca Voi Xanh Gas Field From ExxonMobil
  https://discoveryalert.com/news/ca-voi-xanh-gas-field-petronas-operator-november-2026/
  > PETRONAS Takes Over Vietnam’s Ca Voi Xanh Gas Field From ExxonMobil - PETRONAS subsidiary PC Vietnam Limited took operatorship of the Ca Voi Xanh gas field on 20 November 2026 with a 53.75% interest, ending ExxonMobil's role as project leader on a discovery waiting since 2011.
## AVGO  (8 leads)
- Tue 01 Dec | Gotrade | Broadcom Stock (AVGO) Rises 3.8% on Morgan Stanley Note (Nov 30)
  https://www.heygotrade.com/en/news/broadcom-avgo-stock-news-december-1-2026/
  > AI-powered contentSome parts of this article are powered by AI. - Broadcom (AVGO) rose 3.83% to $324.30 on Monday, November 30, 2026, on volume 25.04% above average. - The stock beat QQQ (Nasdaq-100 ETF) by 2.73 percentage points but remains 34.48% below its 52-week high ahead of earnings on Dec.
- Tue 01 Dec | The Globe and Mail | Broadcom Stock Has Bounced About 11% off Its November Closing Low. Here's What I Think of It Now.
  https://www.theglobeandmail.com/investing/markets/stocks/AVGO-Q/pressreleases/9068159/broadcom-stock-has-bounced-about-11-off-its-november-closing-low-here-s-what-i-think-of-it-now/
  > - Broadcom's adjusted earnings per share grew from $2.05 to $3.32 between its first and third quarters of fiscal 2026. - Broadcom trades at roughly 17 times analysts' consensus earnings estimate for fiscal 2027. - Today's price gives little credit to management's profit target for fiscal 2028.
- Tue 01 Dec | Crypto Briefing | Broadcom stock rebounds from monthly lows as AI chip growth accelerates
  https://cryptobriefing.com/broadcom-stock-rebounds-ai-chip-growth/
  > Wall Street's top-pick calls and a steep AI revenue ramp pulled the chipmaker off its lowest levels since July 2025 For much of November 2026, Broadcom shares trailed the other AI chip stocks. [Figures on the page: consolidated; one quarter; attributable to shareholders. Check which one each figure is.]
- Tue 01 Dec | FXLeaders | Morgan Stanley Shifts Its Top Chip Stock From Nvidia to Broadcom as AVGO Stock Tries to Resume Uptrend
  https://www.fxleaders.com/news/2026/11/30/morgan-stanley-shifts-its-top-chip-stock-from-nvidia-to-broadcom-as-avgo-stock-tries-to-resume-uptrend/
  > Morgan Stanley Shifts Its Top Chip Stock From Nvidia to Broadcom as AVGO Stock Tries to Resume Uptrend [Figures on the page: unaudited or preliminary; one quarter. Check which one each figure is.]
- Tue 01 Dec | BigGo Finance | Morgan Stanley Says Correction Is Over, Calls It a Buying Opportunity — Touts Broadcom, Alphabet
  https://finance.biggo.com/news/b93f651e-55df-4e92-a10e-6a0de0bc073d
- Mon 30 Nov | TIKR.com | Broadcom Rises 4% on Morgan Stanley’s Top Pick Nod: Analyst Says Slump “Sets the Stock Up Nicely”
  https://www.tikr.com/blog/broadcom-rises-4-on-morgan-stanleys-top-pick-nod-analyst-says-slump-sets-the-stock-up-nicely?ref=tikrblog
- Mon 30 Nov | TIKR.com | Broadcom, AMD and Micron Offer Nvidia’s AI Exposure “Without All the Drama,” per Gil Luria
  https://www.tikr.com/blog/broadcom-amd-and-micron-offer-nvidias-ai-exposure-without-all-the-drama-per-gil-luria?ref=tikrblog
- Mon 30 Nov | Kalkine Media | Broadcom (NASDAQ:AVGO) Strengthens Its Role In AI Infrastructure
  https://kalkinemedia.com/us/stocks/technology/broadcom-nasdaqavgo-strengthens-its-role-in-ai-infrastructure
## BRK.B  (8 leads)
- Tue 01 Dec | Pluang | Berkshire held 37% of its portfolio in Apple an...
  https://pluang.com/en/news-feed/berkshire-hathaway-greg-abel-saham-ai-apple-alphabet
  (page: did not load (403))
- Tue 01 Dec | The Motley Fool | Warren Buffett’s Successor, Greg Abel, Has 37% of Berkshire Hathaway’s $304 Billion Portfolio Invested in These 2 Artificial Intelligence (AI) Stocks
  https://www.fool.com/investing/2026/12/01/warren-buffett-s-successor-greg-abel-has-37-of-berkshire-hathaway-s-usd304-billion-portfolio-invested-in-these-2-artificial-intelligence-ai-stocks/
  > - Apple and Alphabet together make up 37% of Berkshire's portfolio. - Apple is the best-performing Magnificent Seven stock this year, driven in part by a differentiated AI strategy and strong financial results.
- Tue 01 Dec | BigGo Finance | 96-Year-Old Buffett Rushes to Transfer Wealth, Donates NT$180.1 Billion Before Thanksgiving—Four Times Last Year's Amount
  https://finance.biggo.com/news/5be84d5b-034b-4af7-82fe-6a4e3b65c04e
  > 96-Year-Old Buffett Rushes to Transfer Wealth, Donates NT$180.1 Billion Before Thanksgiving—Four Times Last Year's Amount "Oracle of Omaha" Warren Buffett announced in his annual shareholder letter on the eve of Thanksgiving that he had converted 6,150 Berkshire Hathaway Class A shares into 9,225,000 Class B shares and donated all of them to four family foundations.
## WMT  (8 leads)
- Tue 01 Dec | Allrecipes | Walmart Is Clearing Out Kitchen Gear From Lodge, Rubbermaid, and More—the Best Deals Start at 40 Cents Apiece
  https://www.allrecipes.com/walmart-clearance-deals-november-2026-12267567
  (page: did not load (403))
- Tue 01 Dec | JournalArta | Walmart stock price: WMT holds above $124.86 support
  https://journalarta.com/en/2026/12/01/walmart-stock-holds-above-124-86-support-after-mondays-decline/
  > Walmart stock holds above $124.86 support after Monday’s decline Walmart shares closed at $130.03 after their largest daily decline since September, though they remain above 20-day support and have gained over the past month. Walmart stock may have room to test its recent highs again while it holds above $124.86, a 20-day support level.
- Tue 01 Dec | Webull | If You'd Invested $10,000 in Walmart Stock 20 Years Ago, Here's How Much You'd Have Today
  https://www.webull.com/news/16001550329275392
  (page read: it never names the company, so probably not about it: skip)
- Tue 01 Dec | scanx.trade | Walmart stock falls 2.62% as capital rotates out of consumer staples
  https://scanx.trade/stock-market-news/equity-markets/walmart-stock-falls-2-62-capital-rotates-out-consumer-staples/57607516
  > Walmart stock falls 2.62% as capital rotates out of consumer staples - Walmart shares fell 2.62% to $129.65 on Monday due to sector rotation. - Consumer Staples sector (XLP) dropped 1.62%, ranking last among sectors. - Black Friday spending rose 11.1% YoY to $13.1 billion, per Adobe Analytics.
- Tue 01 Dec | Industry Odisha | Flipkart CEO Exit: Walmart International Chief to Visit India, Esop Payout Likely
  https://www.industryodisha.com/business/flipkart-ceo-exit-walmart-international-chief-to-visit-india-esop-payout-likely
- Mon 30 Nov | TIKR.com | Is the “Real Bubble” in Walmart and Costco? They Trade at More Than 3x Alphabet’s Multiple
  https://www.tikr.com/blog/is-the-real-bubble-in-walmart-and-costco-they-trade-at-more-than-3x-alphabets-multiple?ref=tikrblog
- Mon 30 Nov | scanx.trade | Mizuho raises Walmart price target to $135, maintains outperform
  https://scanx.trade/stock-market-news/companies/mizuho-raises-walmart-price-target-135-maintains-outperform/55879063
- Mon 30 Nov | MarketBeat | Walmart (NASDAQ:WMT) Stock Falls 2.3% - Here's Why
  https://www.marketbeat.com/instant-alerts/price-walmart-nasdaq-wmt-stock-falls-23-heres-why-2026-11-30/
## V  (8 leads)
- Mon 30 Nov | Yahoo Finance | Visa Inc. (V) is Officially the #8 Stock Among Hedge Funds
  https://finance.yahoo.com/markets/stocks/articles/visa-inc-v-officially-8-224308773.html
  > We just published our quarterly rankings of the 30 Most Popular Stocks Among Hedge Funds and Visa Inc. Crushing the stock market consistently is the ultimate challenge in investing. Yet most investors completely overlook the powerhouse data we have been sharing on Insider Monkey since 2010.
- Mon 30 Nov | Investing.com India | Form 8K Visa Inc For: 30 November By Investing.com
  https://in.investing.com/news/stock-market-news/form-8k-visa-inc-for-30-november-93CH-5731252
  (page: did not load (403))
- Mon 30 Nov | Investing.com | Guggenheim initiates Visa stock coverage with Neutral rating
  https://www.investing.com/news/analyst-ratings/guggenheim-initiates-visa-stock-coverage-with-neutral-rating-93CH-5056902
  (page: did not load (403))
## ORCL  (8 leads)
- Tue 01 Dec | Blockchain News | Oracle (ORCL) Stock Price Prediction: Oracle steadies above pivot as buyers test resistance with earnings ahead
  https://blockchain.news/news/20261201-price-prediction-orcl-oracle-steadies-above-pivot-as-buyers
  > What the tape is saying Oracle (ORCL) finished at $111.15, up 1.27% on the day, after trading between $107.58 and $112.51 over the last 24 hours.
- Tue 01 Dec | FXLeaders | Oracle Outlook: ORCL Stock Attempts Double-Bottom Reversal as OpenAI Funding Eases the Debt Concerns
  https://www.fxleaders.com/news/2026/11/30/oracle-outlook-orcl-stock-attempts-double-bottom-reversal-as-openai-funding-eases-the-debt-concerns/
  > Oracle Outlook: ORCL Stock Attempts Double-Bottom Reversal as OpenAI Funding Eases the Debt Concerns Oracle has defended the psychologically important $100 support level for a second time, raising hopes of a potential double-bottom formation after more than a year of selling.
- Mon 30 Nov | MarketBeat | Oracle (NYSE:ORCL) Stock Jumps 3.4% - Should You Buy?
  https://www.marketbeat.com/instant-alerts/price-oracle-nyse-orcl-stock-jumps-34-should-you-buy-2026-11-30/
  > Oracle (NYSE:ORCL) Stock Jumps 3.4% - Should You Buy? - Oracle shares rose 3.4% to about $110.77 on trading volume 12% above average. - Bullish coverage cites a reported $664 billion AI backlog, but investors are weighing whether it converts into cash flow and whether debt-funded expansion could pressure credit quality.
- Mon 30 Nov | GuruFocus | Oracle Corp (ORCL) Stock Up 3.1% and Still Undervalued -- GF Score: 89/100
  https://www.gurufocus.com/news/9230685/oracle-corp-orcl-stock-up-31-and-still-undervalued-gf-score-89100
  (page: did not load (403))
- Mon 30 Nov | JournalArta | Oracle stock price today
  https://journalarta.com/en/2026/12/01/oracle-stock-faces-a-test-at-128-38-after-closing-at-110-44/
- Mon 30 Nov | FinanceFeeds | Oracle Stock Plunges 47% in 2026 as Debt Default Insurance Costs Hit Record Highs
  https://financefeeds.com/oracle-stock-plunges-47-in-2026-as-debt-default-insurance-costs-hit-record-highs/
- Mon 30 Nov | Yahoo Finance | Oracle stock is crumbling as investors rush to insure against potential debt disaster
  https://finance.yahoo.com/technology/article/oracle-stock-is-crumbling-as-investors-rush-to-insure-against-potential-debt-disaster-183546044.html
- Mon 30 Nov | GuruFocus | Oracle Stocks Climb 3.61% as Hyperscalers Bounce on Fiscal Quart
  https://www.gurufocus.com/news/9230158/oracle-stocks-climb-361-as-hyperscalers-bounce-on-fiscal-quarters-final-day
## COST  (8 leads)
- Tue 01 Dec | 24/7 Wall St. | Michael Burry Just Warned That the Market's 'Generals' Fall Last and Counts Costco Among Them. A 68-Year-Old Widow With 1,000 Shares Gets $30,000 on Friday, and Costco Fell 49% After the 2007 Market 
  https://247wallst.com/investing/2026/11/30/michael-burry-just-warned-that-the-markets-generals-fall-last-and-counts-costco-among-them-a-68-year-old-widow-with-1000-shares-gets-30000-on-friday-and-costco-fell-49-after-the-2007-ma
  > Michael Burry Just Warned That the Market’s ‘Generals’ Fall Last and Counts Costco Among Them. A 68-Year-Old Widow With 1,000 Shares Gets $30,000 on Friday, and Costco Fell 49% After the 2007 Market Peak A 68-year-old widow with 1,000 Costco shares gets a $30,000 check on Friday. [Figures on the page: nine months; first half. Check which one each figure is.]
- Tue 01 Dec | Benzinga | Here's Why Michael Burry Bet Against Apple, Costco and 8 Other Stocks
  https://www.benzinga.com/trading-ideas/short-ideas/26/11/63731973/heres-why-michael-burry-bet-against-apple-costco-and-8-other-stocks
  (page: did not load (403))
- Mon 30 Nov | Kalkine Media | Can Costco Wholesale (NASDAQ:COST) Sustain Its Retail Edge?
  https://kalkinemedia.com/us/stocks/consumer/can-costco-wholesale-nasdaqcost-sustain-its-retail-edge
  > - Costco reported stronger quarterly financial performance. - A special dividend adds to its latest corporate developments. Costco Wholesale Corporation (NASDAQ:COST) Consumer Defensive Costco Wholesale Corp (NASDAQ:COST) 1079.73 USD 0.000 0.000% Last Updated at: 2026-11-30T21:00:00Z is attracting renewed attention as its latest business performance highlights the strength of its membership-based retail model.
## NFLX  (8 leads)
- Tue 01 Dec | Yahoo Finance | NFLX Stock: Netflix Reportedly Recruits ‘Barbie’ And ‘Sinner’ Producers To Lead New Film Label
  https://finance.yahoo.com/media-advertising/articles/nflx-stock-netflix-reportedly-recruits-035306081.html
  > - The new hires from Warner Bros. Discovery come as Netflix looks to overhaul its content business amid competitive threats and a slowdown in growth. - Abdy and De Luca were part of WBD's motion picture group when Netflix made its bid to acquire the company's studio assets.
- Tue 01 Dec | Kalkine Media | What Is Behind Netflix’s (NASDAQ:NFLX) Recent Market Weakness?
  https://kalkinemedia.com/us/stocks/communication/what-is-behind-netflixs-nasdaqnflx-recent-market-weakness
  > - Share count reduction in the latest quarter ran well ahead of free cash flow, a record for the company. - The shares trade close to their yearly low despite rising operating income and a higher margin outlook.
- Mon 30 Nov | MarketBeat | Netflix (NASDAQ:NFLX) Stock Jumps 1.1% - Should You Buy?
  https://www.marketbeat.com/instant-alerts/price-netflix-nasdaq-nflx-stock-jumps-11-should-you-buy-2026-11-30/
  > Netflix (NASDAQ:NFLX) Stock Jumps 1.1% - Should You Buy? - Netflix shares rose 1.1% to $61.58 in midday trading, on volume 11% above average. Analysts have a “Moderate Buy” consensus and an average price target of $89.14.
## INTC  (8 leads)
- Tue 01 Dec | Blockchain News | Intel (INTC) Stock Price Prediction: Recovery above short-term averages meets mixed momentum and heavy analyst skepticism
  https://blockchain.news/news/20261201-price-prediction-intc-recovery-above-short-term-averages-meets
  > Price action: a bounce, but not a clean trend reversal Intel (INTC) finished at $59.25, up 0.54% on the session, with a 24-hour range of $57.64 to $60.87. That keeps the stock above both its 7-day SMA at $57.19 and 20-day SMA at $56.64, which is the clearest near-term constructive signal in the tape. [Figures on the page: unaudited or preliminary; one quarter. Check which one each figure is.]
- Tue 01 Dec | FinanceFeeds | Intel Stock $59.20: 10% November Loss, Marvell Up Tonight
  https://financefeeds.com/intel-intc-stock-59-tuesday-after-10-percent-november-loss-marvell-tonight-bull-62-bear-54/
  > - Latest close: $59.20 on Monday 30 November, up $1.80 or 3.14 percent; range $57.52-$59.57 on volume of 125.9 million shares (Yahoo Finance). - After hours: $59.08 at 7:59 p.m. - November: down 10.0 percent from the 30 October close of $65.76. The best close of the month was $62.50 on 11 November.
- Tue 01 Dec | CEOWORLD magazine | Billionaire George Soros Fund Management Grew Its Intel Stake 2,730% to $340 Million in One Quarter
  https://ceoworld.biz/2026/12/01/billionaire-george-soros-fund-management-grew-its-intel-stake-2730-to-340-million-in-one-quarter/
  > Soros Fund Management multiplied its Intel stake 28-fold in the third quarter, making the chipmaker its largest stock position, and the filing that revealed it arrived two weeks after Intel’s worst month in years. [Figures on the page: first half; one quarter. Check which one each figure is.]
- Tue 01 Dec | JournalArta | Intel stock closes at $59.20 as rebound approaches $62.50 resistance
  https://journalarta.com/en/2026/12/01/intel-stock-closes-at-59-20-as-rebound-approaches-62-50-resistance/
  > Intel stock closes at $59.20 as rebound approaches $62.50 resistance Intel shares rose for a second consecutive session, but the rebound faces a test at the 20-day high after a prolonged decline. Intel stock’s rebound may face a test near $62.50, the 20-day high, even as the shares regain ground after a steep decline.
- Mon 30 Nov | Yahoo Finance | Intel Corporation (INTC) is Officially the #7 Stock Among Hedge Funds
  https://finance.yahoo.com/markets/stocks/articles/intel-corporation-intc-officially-7-224239708.html
- Mon 30 Nov | MarketBeat | Intel (NASDAQ:INTC) Shares Up 3.1% - Still a Buy?
  https://www.marketbeat.com/instant-alerts/price-intel-nasdaq-intc-shares-up-31-still-a-buy-2026-11-30/
- Mon 30 Nov | Pluang | Soros Fund boosts Intel stake 2,730% to $340M, making it top holding by Sept 30, 2026.
  https://pluang.com/en/news-feed/dana-george-soros-tambah-saham-intel-2730-persen-posisi-terbesar
- Mon 30 Nov | 재경일보 | Intel Shares Gain 3.1% on Report SK Hynix Eyes Ohio Campus for DRAM Fab : Business/Industry : JKN
  https://news.jkn.co.kr/editions/english/post/1135827
## LLY  (8 leads)
- Tue 01 Dec | Kalkine Media | Can Eli Lilly (NYSE:LLY) Wow The Market With Its Innovation Day Event?
  https://kalkinemedia.com/us/stocks/healthcare/can-eli-lilly-nyselly-wow-the-market-with-its-innovation-day-event
  > Eli Lilly and Company (NYSE:LLY) Healthcare Eli Lilly and Company (NYSE:LLY) 1410.85 USD +18.465 1.326% Last Updated at: 2026-11-30T20:49:00Z is preparing to host Innovation Day, a webcast event that will cover innovation at the company, research and development strategy and capital allocation priorities.
- Mon 30 Nov | Pluang | Eli Lilly's pipeline offers $50B+ growth beyond obesity, says UBS, with potential $150B revenue by 2030-35.
  https://pluang.com/en/news-feed/peluang-pertumbuhan-eli-lilly-50miliar-dolar-lebih-dari-obesitas-ubs
  (page: did not load (403))
- Mon 30 Nov | Proactive financial news | Eli Lilly pipeline offers $50B growth opportunity beyond obesity, says UBS
  https://www.proactiveinvestors.com/companies/news/1102682/eli-lilly-pipeline-offers-50b-growth-opportunity-beyond-obesity-says-ubs-1102682.html
  > Eli Lilly and Co (NYSE:LLY) has more than $50 billion in potential peak sales opportunities across five therapeutic areas beyond obesity, according to UBS, which believes its expanding drug pipeline could sustain growth well into the 2030s.
Read 76 lead pages for you (logged in the research log); open a page only where the excerpt is not enough.
- No leads: JUFO, ALCN.
