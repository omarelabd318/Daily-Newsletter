# Desk brief, Sunday, December 27, 2026

Built by run_data.py. Work for the run, not for publication.

## Steps
- **intraday**: FAILED in 420s (GitHub Actions). STOPPED after 420s
    STOPPED after 420s
- **rates**: ok in 1s (GitHub Actions). Rates: VIX to 2026-12-24 (14.82); Treasury yields to 2026-12-24 (10-year 5.04%).
- **valuation**: FAILED in 240s (GitHub Actions). STOPPED after 240s
    STOPPED after 240s
- **movers**: ok in 134s (GitHub Actions). Market values: 21 of 39 updated
- **calendar**: ok in 1s (GitHub Actions). 2027-03-11 AVGO results  2027-01-31
- **indicators**: ok in 0s (GitHub Actions). indicators: 49 series; EGX30 mixed, RSI 51.0
- **fairvalue**: ok in 1s (GitHub Actions). fair value: 54 stocks, k 17.1%, median P/E 9.5; cheapest ENGC +115%, AMOC +97%, MASR +86%; dearest BTFH -62%, MOIN -62%, ARAB -76%
- **views**: ok in 0s (GitHub Actions). Views: nothing to change.
- **results**: ok in 53s (GitHub Actions). 
- **news**: ok in 135s (GitHub Actions). 
- **leads**: ok in 199s (GitHub Actions). 
- **sources**: english.mubasher.info: 4 failed, 0 needed a retry (fetch_movers.py); query2.finance.yahoo.com: 2 failed, 0 needed a retry (fetch_intraday.py); api.nasdaq.com: 29 failed, 0 needed a retry (fetch_intraday.py, fetch_valuation.py, fetch_movers.py); data.sec.gov: 7 failed, 0 needed a retry (results_due.py); news.google.com: 0 failed, 3 needed a retry.

## Since the last desk (2026-12-26, closes as of 2026-12-24)
- EGX sessions to cover: none.
- News leads reach back 3 days. Write the sections, stories and stock news across every session since the last desk, not only the latest one; the movers of the sessions in between are under "missed" below.

## What moved (latest close against the one before)
- EGX30 50,760.80 (+0.00%); EGX70 EWI 16,673.30 (+0.71%); USD/EGP 53.98 (-0.01%); Gold 21K 5,640.00 (+0.09%); Brent 88.22 (-2.68%); S&P 500 7,430.93 (+0.71%); Nasdaq 25,187.15 (+0.63%); Bitcoin 49,517.00 (+0.90%)
- Since the last desk's closes (2026-12-24): EGX30 -0.09%; EGX70 EWI +0.71%; USD/EGP -0.01%; Gold 21K +0.18%; Brent -2.68%; S&P 500 +0.71%; Nasdaq +0.63%
- Desk stocks that moved 3% or more (each needs its leads opened and a stock line in the research log): MFPC +3.0%.
- Trend and momentum worth a mention (description only, never a reason on its own):
    - MFPC: In a downtrend: below its 50-day average, which is below the 200-day; RSI 43, neither stretched nor washed out; the 50-day average crossed below the 200-day 2 sessions ago; momentum turned up today (MACD crossed its signal line).
    - ORAS: No clear trend: 6.9% below its 50-day average and 2.1% above the 200-day; RSI 44, neither stretched nor washed out; momentum turned up today (MACD crossed its signal line).
    - AAPL: No clear trend: 0.0% above its 50-day average and 10.7% above the 200-day; RSI 53, neither stretched nor washed out; momentum turned up today (MACD crossed its signal line).

## Movers that still need a reason (top five each way, 5% or more)
- None: every one has a reason or is under 5%.

Leads for them (open before using; never guess a reason):
```
EGX: Mubasher's list failed (HTTP Error 401: Unauthorized); reading the session from TradingView
EGX: 2026-12-24 (TradingView's previous closes, read during the next session; Mubasher's list refused), 188 stocks
EGX week and month: EGX stocks trading at least EGP 1m a day on average (201)
US: 2026-12-25, 847 companies
US week and month: US companies worth $10bn or more (846)
EGX30 heatmap: 2026-12-24, 31 members
US heatmap: 2026-12-25, 100 members
Market values: 21 of 39 updated

# EGX 2026-12-24
## MOIN +7.4%  Mohandes Insurance
- Fri 25 Dec | Yahoo! Finance Canada | Mohandes Insurance Company (MOIN.CA) Seasonal Returns Chart - Yahoo Finance
  https://ca.finance.yahoo.com/quote/MOIN.CA/seasonality/
## INEG +7.1%  Integrated Engineering Group
- no headlines found
## AMER +6.8%  Amer Group Holding
- Thu 24 Dec | آراب فاينانس | Amer Group approves ANC restructuring ahead of EGX listing
  https://www.arabfinance.com/en/news/newdetails/amer-group-approves-anc-restructuring-ahead-of-egx-listing
## ICFC +3.6%  International Co. for Fertilizers & Chemicals
- Thu 24 Dec | TradingView | International Co. for Fertilizers & Chemicals Market Cap – EGX:ICFC
  https://www.tradingview.com/symbols/EGX-ICFC/financials-market-cap/
## RREI +3.6%  Arab Real Estate Investment
- Sat 26 Dec | TradingView | Arab Real Estate Investment Co. Market Cap – EGX:RREI
  https://www.tradingview.com/symbols/EGX-RREI/financials-market-cap/
## CRST -3.5%  Creast mark For Contracting
- no headlines found
## ZEOT -2.8%  Extracted Oils & Derivatives
- Fri 25 Dec | TradingView | Extracted Oils & Derivatives Co. Market Cap – EGX:ZEOT
  https://www.tradingview.com/symbols/EGX-ZEOT/financials-market-cap/
## AREH -2.6%  Egyptian Real Estate Group
- Sat 26 Dec | TradingView | Egyptian Real Estate Group Market Cap – EGX:AREH
  https://www.tradingview.com/symbols/EGX-AREH/financials-market-cap/
## SPIN -2.4%  Alexandria Spinning & Weaving
- no headlines found
## HBCO -2.2%  Heibco for Commercial Investments & Real Estate Development
- no headlines found

# US 2026-12-25
## MAAS +18.9%  Maase
- Thu 24 Dec | kalkine.ca | Maase (NASDAQ:MAAS) Surges 19% to $24.30, Lifting Its Market Value to $9.03 Billion
  https://kalkine.ca/news/technology/maase-nasdaqmaas-surges-19-to-2430-lifting-its-market-value-to-903-billion
- Thu 24 Dec | kalkine.com | What Maase (NASDAQ:MAAS) Investors Should Know as Stock Gains 19% and Market Value Reaches $9.03 Billion
  https://kalkine.com/news/technology/what-maase-nasdaqmaas-investors-should-know-as-stock-gains-19-and-market-value-reaches-903-billion
- Thu 24 Dec | Seeking Alpha | Maase gains 26%, extending strong monthly gains (MAAS)
  https://seekingalpha.com/news/4686652-maase-gains-26-exnteding-strong-monthly-gains
- Thu 24 Dec | GuruFocus | Maase (MAAS) Stock Jumps 14.5% Today
  https://www.gurufocus.com/news/9270758/maase-maas-stock-jumps-145-today
## MSTR +7.3%  Strategy
- Sun 27 Dec | TradingView | Key facts: Strategy buys BTC; shareholder downside exposure grows; repurchases $2.02B STRC
  https://www.tradingview.com/news/tradingview:4338c2e883df2:0-key-facts-strategy-buys-btc-shareholder-downside-exposure-grows-repurchases-2-02b-strc/
- Sun 27 Dec | Stock Traders Daily | Price-Driven Insight from (BDSX) for Rule-Based Strategy
  https://news.stocktradersdaily.com/news_release/11/Price-Driven_Insight_from_BDSX_for_Rule-Based_Strategy_122726022001_1798356003.html
- Sat 26 Dec | Simply Wall St | Strategy (MSTR) Stock Could Be Undervalued Despite Its 59% Slump
  https://simplywall.st/stocks/us/software/nasdaq-mstr/strategy/news/strategy-mstr-stock-could-be-undervalued-despite-its-59-slum
- Sat 26 Dec | Cryptonews.net | MSTR Stock Price Outlook: 3 Catalysts That Could Move Strategy Shares in January 2027
  https://cryptonews.net/news/analytics/33950705/
## GNRC +6.4%  Generac Holdings
- Fri 25 Dec | Simply Wall St | Generac (GNRC) Stock May Trade At A Discount Following Its 83% Run
  https://simplywall.st/stocks/us/capital-goods/nyse-gnrc/generac-holdings/news/generac-gnrc-stock-may-trade-at-a-discount-following-its-83
- Fri 25 Dec | 24/7 Wall St. | "The Bulk Power Overhang Is Over": Why Generac Stock Keeps Surging
  https://247wallst.com/investing/2026/12/25/the-bulk-power-overhang-is-over-why-generac-stock-keeps-surging/
- Fri 25 Dec | MEXC | Why Is Generac (GNRC) Stock Up 6%? What the DOE Grid Proposal Means for Data Centers
  https://www.mexc.com/crypto-pulse/article/why-is-generac-gnrc-stock-up-6-what-the-doe-grid-proposal-means-for-data-centers-205113
- Fri 25 Dec | Investing.com Nigeria | Dell, Generac among market cap stock movers on Thursday By Investing.com
  https://ng.investing.com/news/stock-market-news/dell-generac-among-market-cap-stock-movers-on-thursday-93CH-2876347
## TPR +5.8%  Tapestry
- Sat 26 Dec | The Cryptonomist | Tapestry stock gains 5.79% to $129.87
  https://en.cryptonomist.ch/2026/12/26/tapestry-stock-gains-579/
- Fri 25 Dec | 재경일보 | Tapestry Shares Advance as Retail Sector Gains Momentum in New York
  https://news.jkn.co.kr/editions/english/post/1196646
- Fri 25 Dec | Nasdaq | Wall Street Analysts Believe Tapestry (TPR) Could Rally 26.06%: Here's is How to Trade
  https://www.nasdaq.com/articles/wall-street-analysts-believe-tapestry-tpr-could-rally-2606-heres-how-trade
- Thu 24 Dec | GuruFocus | Tapestry (TPR)'s True Value: Is It Overpriced? An In-Depth Exploration
  https://www.gurufocus.com/news/9270921/tapestry-tprs-true-value-is-it-overpriced-an-indepth-exploration
## U +4.1%  Unity Software
- Sat 26 Dec | Yahoo Finance | Unity (U) Stock Looks About Right Following Fresh AI Ad Growth News
  https://finance.yahoo.com/markets/stocks/articles/unity-u-stock-looks-following-190534191.html
- Sat 26 Dec | Yahoo Finance | What’s Behind Unity Software (U) Shares Moving Today?
  https://finance.yahoo.com/markets/stocks/articles/behind-unity-software-u-shares-180543893.html
- Sat 26 Dec | Yahoo Finance | Does First GAAP Profit Change The Bull Case For Unity Software (U)?
  https://finance.yahoo.com/markets/stocks/articles/does-first-gaap-profit-change-170824474.html
- Thu 24 Dec | GuruFocus | Unity Software (U) Up 4.1%, GF Value Says Overvalued
  https://www.gurufocus.com/news/9270893/unity-software-u-up-41-gf-value-says-overvalued?utm_source=marketwatch&utm_medium=syndication&utm_campaign=headlines&utm_term=U&r=4bf001661e6fdd88d0cd7a5659ff9748&mod=mw_quote_news
## SMTC -3.8%  Semtech
- Fri 25 Dec | Yahoo Finance | Can Semtech (SMTC) Sustain A Discount After Export Control Pressure?
  https://finance.yahoo.com/markets/stocks/articles/semtech-smtc-sustain-discount-export-081044778.html
- Thu 24 Dec | GuruFocus | Semtech (SMTC)'s True Worth: Is the Stock Really Overpriced? A Comprehensive Valuation Analysis
  https://www.gurufocus.com/news/9270976/semtech-smtcs-true-worth-is-the-stock-really-overpriced-a-comprehensive-valuation-analysis
- Thu 24 Dec | GuruFocus | Semtech (SMTC) Falls 3.8%, GF Score 76/100
  https://www.gurufocus.com/news/9270900/semtech-smtc-falls-38-gf-score-76100
- Thu 24 Dec | StockInvest.us | Semtech Stock Price Forecast. Should You Buy SMTC?
  https://stockinvest.us/stock/SMTC
## TSEM -3.7%  Tower Semiconductor
- Sat 26 Dec | AD HOC NEWS | Tower Semiconductor stock: Q3 results fuel photonics expansion
  https://www.ad-hoc-news.de/boerse/news/corporate-news/tower-semiconductor-stock-q3-results-fuel-photonics-expansion/70702228
- Sat 26 Dec | Simply Wall St | Tower Semiconductor (TSEM) Shares Dropped, What Is Behind The Fresh Attention?
  https://simplywall.st/stocks/us/semiconductors/nasdaq-tsem/tower-semiconductor/news/tower-semiconductor-tsem-shares-dropped-what-is-behind-the-f
- Thu 24 Dec | StockInvest.us | Tower Semiconductor Stock Price Forecast. Should You Buy TSEM?
  https://stockinvest.us/stock/TSEM
- Thu 24 Dec | kalkine.ca | Tower Semiconductor (NASDAQ:TSEM) Slips 4% to $133.07 as Fourth-Quarter Revenue Target Sits at $600 Million
  https://kalkine.ca/news/technology/tower-semiconductor-nasdaqtsem-slips-4-to-13307-as-fourth-quarter-revenue-target-sits-at-600-million
## BEP -3.6%  Brookfield Renewable Partners
- Sun 27 Dec | Yahoo Finance | Brookfield Renewable Partners (TSX:BEP) Stock Could Be 45% Overvalued On Its Dividend Outlook
  https://finance.yahoo.com/markets/stocks/articles/brookfield-renewable-partners-tsx-bep-070637944.html
- Sun 27 Dec | Yahoo Finance | Brookfield Renewable Partners (TSX:BEP) Shares Look 45% Above Fair Value Following Shelf Filing
  https://finance.yahoo.com/markets/stocks/articles/brookfield-renewable-partners-tsx-bep-060658597.html
- Sat 26 Dec | AD HOC NEWS | Brookfield Asset Management stock: hydro deal values portfolio at $3.4 billion
  https://www.ad-hoc-news.de/boerse/news/corporate-news/brookfield-asset-management-stock-hydro-deal-values-portfolio-at-3-4-billion/70701713
- Sat 26 Dec | Yahoo! Finance Canada | BEP.TO Interactive Stock Chart | Brookfield Renewable Partners L.P. Stock - Yahoo Finance
  https://ca.finance.yahoo.com/chart/BEP.TO
## CRDO -2.9%  Credo Technology Group Holding
- Sat 26 Dec | Simply Wall St | Credo Technology Group Holding (CRDO) Dropped, So What Is Driving Attention Now?
  https://simplywall.st/stocks/us/semiconductors/nasdaq-crdo/credo-technology-group-holding/news/credo-technology-group-holding-crdo-dropped-so-what-is-drivi
- Thu 24 Dec | StockInvest.us | Credo Technology Group Holding Stock Price Forecast. Should You Buy CRDO?
  https://stockinvest.us/stock/CRDO
- Thu 24 Dec | The Globe and Mail | Credo Technology Appoints Richardson Director as Lam Resigns
  https://www.theglobeandmail.com/investing/markets/stocks/CRDO-Q/pressreleases/9432326/credo-technology-appoints-richardson-director-as-lam-resigns/
- Thu 24 Dec | Yahoo Finance | Credo Technology Group Holding (CRDO) Stock Looks Cheap Relative To Fair Value
  https://finance.yahoo.com/markets/stocks/articles/credo-technology-group-holding-crdo-170900562.html
## TER -2.7%  Teradyne
- Sat 26 Dec | Simply Wall St | How Investors Are Reacting To Teradyne Stock As Robotics Turns Profitable
  https://simplywall.st/stocks/us/semiconductors/nasdaq-ter/teradyne/news/how-investors-are-reacting-to-teradyne-stock-as-robotics-tur
- Fri 25 Dec | Webull | Teradyne Inc. Stock Falls 2.7%, Underperforms Peers
  https://www.webull.com/news/16150756410147840
- Fri 25 Dec | Yahoo Finance UK | Teradyne, Inc. (TER) Stock forecasts
  https://uk.finance.yahoo.com/research/reports/ARGUS_4292_QuantitativeReport_1797984000000
- Fri 25 Dec | Yahoo Finance | Teradyne (TER) Stock May Trade At A Premium On Robotics Profit News
  https://finance.yahoo.com/markets/stocks/articles/teradyne-ter-stock-may-trade-070906477.html
```

## Results to record (results_due.py)
- No new results waiting: every desk stock that reported in the period is recorded.
- lastResults written but set_results.py not run, so the P/E is still on the old quarter: TMGH, PHDC, SWDY, FWRY, HRHO, JUFO, ALCN, MFPC, EAST, EFIH, AMOC, SKPC, EFID.
- Already recorded: COMI, ABUK, ETEL, ORAS, CLHO, EMFD, BQDC, EGAL.

## Coming up (seven days)
- Nothing dated in the calendar.

## Views
- due 2026-12-31: Brent stays below $100 through December 31 (open)
- due 2026-12-31: The Nasdaq trails the Dow through December 31 (open)
- due 2026-12-31: Palm Hills eases to EGP 10.20–10.80 by end of December (open)
    Views: nothing to change.

## Fair value
- Changed since the last run: PHAR -3% -> -4% (medium -> low). Dropped out: VALU.
- Figures to check before trusting (a P/E under 3 or upside above 80%): ENGC (P/E 5.1, +115%), AMOC (P/E 4.1, +97%), MASR (P/E 4.7, +86%).
- Notes more than a month old: MASR, EXPA, MFPC, ORHD, EGAL, ABUK, COMI, PHDC, FWRY, ALCN, SWDY, EFIH, BTFH, CLHO, RMDA, JUFO, TMGH, ETEL, HRHO, CANA, MOIN.
- In the ten cheapest or dearest with no note: ENGC, ORWE, EMFD, ARCC, MCQE, PRDC, MTIE, ZMID, AMIA, ARAB.

## Due today
- Light run (no session since Saturday's desk): carry both sections over, update only news, the week ahead and views due; no movers' reasons; side sessions only if there is work for them.
- Sunday: write the desk's note for two more stocks (7 still without one; next: WMT, V), and read the whole fair-value table for figures that cannot be right.

## News leads by stock (stock_news.py; all leads for stocks that moved 2% or more, three for the rest)
News leads for the last 3 days, 2026-12-27. Open each story before using it.
## COMI  (8 leads)
- Sat 26 Dec | شبكة سرمد الإعلامية | انفوجراف سرمد – البنك التجاري الدولي «CIB».. البنك المصري الوحيد ضمن قائمة «فوربس» لأقوى 30 بنكاً في الشرق الأوسط لعام 2026
  https://sarmad.com/360200/
  > • بنك «CIB» يحتل المركز الثاني والعشرين ضمن القائمة جاء البنك التجاري الدولي (CIB) المصري، ضمن قائمة أقوى 30 بنكاً مدرجاً في أسواق المال بالشرق الأوسط لعام 2026، الصادرة عن مجلة «فوربس الشرق الأوسط»، والتي تضم بنوكاً من 8 دول بالمنطقة.
- Sat 26 Dec | اتحاد بنوك مصر | البنك التجاري الدولي – مصر يشهد تداولات بقيمة 1.5 مليار جنيه خلال الأسبوع الماضي
  https://febanks.com/1359232/
  > تصدر سهم المطورون العرب القابضة قائمة تداولات أسهم السوق الرئيسي المتداولة، بدون صفقات، خلال تعاملات الأسبوع الماضي، بقيمة تداولات نحو 1.699 مليار جنيه، وحجم تداولات بلغ 5.749 مليار ورقة مالية. وجاء سهم البنك التجاري الدولي مصر في المركز الثاني بقيمة تداولات بلغت 1.507 مليار جنيه بحجم تداول بلغ 11.860 مليون ورقة مالية.
- Sat 26 Dec | بوابة المصرف | بطاقة ISIC من CIB .. وسيلة دفع للطلاب وخصومات تصل إلى 50% في 130 دولة
  https://www.almasraf.news/بطاقة-isic-من-cib-وسيلة-دفع-للطلاب-وخصومات-تص/
  > تقدم بطاقة ISIC المدفوعة مقدمًا من البنك التجاري الدولي – مصر (CIB) تجربة مصرفية تستهدف الطلاب، من خلال الجمع بين سهولة إدارة المصروفات اليومية وإمكانية التسوق محليًا ودوليًا، والاستفادة من شبكة واسعة من الخصومات والعروض الطلابية.
## TMGH  (2 leads)
- Fri 25 Dec | آراب فاينانس | طلعت مصطفى تحقق 86 مليار جنيه مبيعات عقارية وحجوزات
  https://www.arabfinance.com/ar/news/14768
  (page: only 12 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Thu 24 Dec | مجلة البوصلة الاقتصادية | ارتفاع العقود المستقبلية لـ EGX30 و"طلعت مصطفى".. وانخفاض البنك التجاري الدولي اليوم
  https://alboslanews.com/أسواق-مال/ارتفاع-العقود-المستقبلية-لـ-egx30-وطلعت-مصطفى-وانخفاض-البنك-التجاري-الدولي-اليوم-432951
  > ارتفاع العقود المستقبلية لـ EGX30 و"طلعت مصطفى".. وانخفاض البنك التجاري الدولي اليوم الخميس 24 ديسمبر 2026 -03:30 أظهرت بيانات البورصة المصرية الخاصة بسوق المشتقات المالية اليوم الخميس 24 ديسمبر 2026، صعود العقود الآجلة لمؤشر EGX30.
## ETEL  (2 leads)
- Thu 24 Dec | TradingView | Telecom Egypt Market Cap – EGX:ETEL
  https://www.tradingview.com/symbols/EGX-ETEL/financials-market-cap/
  > Current and historical market cap As of Dec 27, 2026, Telecom Egypt market cap is 247.27 B EGP. It moves with the ETEL stock price and the number of shares outstanding — track both below alongside yearly changes to see what drives Telecom Egypt valuation.
- Thu 24 Dec | اليوم السابع | المصرية للاتصالات تسجل 82 ميجابت في الثانية لسرعة تنزيل الإنترنت خلال الربع الثالث
  https://m.youm7.com/amp/2026/12/24/المصرية-للاتصالات-تسجل-82-ميجابت-في-الثانية-لسرعة-تنزيل-الإنترنت/7667311
  > المصرية للاتصالات تسجل 82 ميجابت في الثانية لسرعة تنزيل الإنترنت خلال الربع الثالث [Figures on the page: unaudited or preliminary; one quarter. Check which one each figure is.]
## PHDC  (1 leads)
- Fri 25 Dec | CNBC عربية | بالم هيلز المصرية تستهدف 750 مليار جنيه مبيعات بمشروع "رأس الحكمة"
  https://www.cnbcarabia.com/151507
  (page: only 0 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## SWDY  (2 leads)
- Sun 27 Dec | جريدة حابي | «السويدي» تخطط للتوسع في الخليج وإفريقيا
  https://hapijournal.com/2026/12/27/السويدي-تخطط-للتوسع-في-الخليج-وإفري/
  > «السويدي» تخطط للتوسع في الخليج وإفريقيا وائل حمدي: الاستفادة من الفرص المتاحة في مشروعات الطاقة والبنية التحتية حمدي أحمد _ تخطط شركة السويدي إليكتريك خلال عام 2027 للتركيز على الأسواق التي تشهد استثمارات متزايدة في قطاع الطاقة، خاصة المملكة العربية السعودية ودول الخليج وإفريقيا. [Figures on the page: standalone; first half. Check which one each figure is.]
- Fri 25 Dec | جامعة سوهاج | Sohag University signs a cooperation protocol with Elsewedy Electric Company to train and qualify students and graduates and provide job opportunities
  https://www.sohag-univ.edu.eg/ar/sohag-university-signs-a-cooperation-protocol-with-elsewedy-electric-company-to-train-and-qualify-students-and-graduates-and-provide-job-opportunities/
  > Hassan Al-Noamani, President of Sohag University, stated that the university signed a joint cooperation protocol with Elsewedy Electric Company, with the aim of implementing joint programs to qualify and train university students and graduates, and prepare qualified cadres to meet the needs of various companies and institutions.
## FWRY  (1 leads)
- Thu 24 Dec | CNBC عربية | فوري المصرية تحصل على موافقة مبدئية بإضافة "التخصيم" لنشاطها
  https://www.cnbcarabia.com/158689
  (page: only 0 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## ABUK  (6 leads)
- Fri 25 Dec | بوابة الأهرام | تغييرات هجومية في المقاولون العرب قبل لقاء أبوقير للأسمدة
  https://gate.ahram.org.eg/News/6039582.aspx
  (page: did not load (403))
- Thu 24 Dec | www.mltzm.com | موبكو وأبوقير للأسمدة يحققان ارتفاعات قوية في الأسهم بالبورصة اليوم
  https://www.mltzm.com/29289
  > موبكو وأبوقير للأسمدة يحققان ارتفاعات قوية في الأسهم بالبورصة اليوم شهدت الأسهم القيادية في البورصة المصرية تباينًا في أدائها خلال ختام تعاملات يوم الخميس، 24 ديسمبر 2026. تصدرت أسهم مصر لإنتاج الأسمدة «موبكو» وأبوقير للأسمدة وراية القابضة قائمة الارتفاعات.
- Thu 24 Dec | https://www.youlyou.com/ | موبكو وأبوقير للأسمدة يقودان ارتفاعات الأسهم الكبيرة بالبورصة اليوم
  https://www.youlyou.com/127980
  > 1- تصدر سهم مصر لإنتاج الأسمدة «موبكو» ارتفاعات الأسهم القيادية بالبورصة المصرية بنسبة 3.04% ليغلق عند 36.29 جنيه. 2- ارتفع سهم أبوقير للأسمدة والصناعات الكيماوية بنسبة 2.72% إلى 71.01 جنيه، تلاه سهم راية القابضة بارتفاع 2.41% إلى 5.94 جنيه. 3- سجل سهم إيديتا للصناعات الغذائية صعودا بنسبة 2.07% ليغلق عند 22.14 جنيه.
- Thu 24 Dec | بوابة أخبار اليوم الإلكترونية | أبوقير للأسمدة تستهدف 6.65 مليار جنيه أرباحًا قبل الضرائب في موازنة 2027
  https://akhbarelyom.com/news/newdetails/4928062/1/أبوقير-للأسمدة-تستهدف-665-مليار-جنيه-أرب
  > أعلنت شركة أبوقير للأسمدة والصناعات الكيماوية، في إفصاح للبورصة المصرية اليوم، عن أبرز القرارات التي أقرها مجلس إدارتها خلال اجتماعه المنعقد أمس الأربعاء، وتصدّرها الاعتماد الإجماعي للإطار العام لمشروع الموازنة التخطيطية للعام المالي 2027، إلى جانب تغييرات في ملف مراجعة الحسابات.
- Thu 24 Dec | مصر تايمز | أبوقير للأسمدة تستهدف تحقيق إيرادات بقيمة 33.24 مليار جنيه خلال العام المالي 2027
  https://www.masrtimes.com/794284
- Thu 24 Dec | خبري نيوز | أكثر من 33.2 مليار جنيه إيرادات متوقعة في موازنة أبو قير للأسمدة للعام المالي 2027
  https://khabrynews.com/219674/
## HRHO  (8 leads)
- Fri 25 Dec | TradingView | EFG Holding S.A.E. Market Cap – EGX:HRHO
  https://www.tradingview.com/symbols/EGX-HRHO/financials-market-cap/
  > Current and historical market cap As of Dec 27, 2026, EFG Holding S.A.E. market cap is 36.63 B EGP. It moves with the HRHO stock price and the number of shares outstanding — track both below alongside yearly changes to see what drives EFG Holding S.A.E.
- Fri 25 Dec | followict | هل تتحقق توقعات «هيرميس» بشأن ارتفاع أسعار خدمات الاتصالات في عام 2027؟
  https://followict.news/هل-تتحقق-توقعات-هيرميس-بشأن-ارتفاع-أ/
  > تتوقع قراءة بحثية حديثة لشركة «إي إف جي هيرميس» إمكانية إقرار زيادات جديدة في أسعار خدمات الاتصالات بالسوق المصرية خلال عام 2027، استناداً إلى تبعات تحركات سعر الصرف في 2026 واستمرار ما وصفته بـ«النهج التنظيمي المرن» تجاه ضوابط التسعير. [Figures on the page: unaudited or preliminary; first half. Check which one each figure is.]
- Fri 25 Dec | المشهد اليمني | "أرتيكس" و"هيرميس" في الواجهة.. كيف حوّل الذكاء الاصطناعي الاختراقات إلى "جرائم مؤتمتة" بأوامر بسيطة؟
  https://www.almashhad.news/news/514577
  > "أرتيكس" و"هيرميس" في الواجهة.. كيف حوّل الذكاء الاصطناعي الاختراقات إلى "جرائم مؤتمتة" بأوامر بسيطة؟ سجلات "هيرميس" تكشف سباق السرعة لا التخفي أظهرت سجلات استعادها فريق سيمينيلي حول أداة "هيرميس" - وهي عميل ذكاء اصطناعي مفتوح المصدر أُطلق في أبريل لتنفيذ المهام بشكل مستقل - أن المهاجمين يفضلون السرعة على السرية.
## CLHO  (1 leads)
- Fri 25 Dec | اخبارك نت | تنفيذ صفقة على 18.36 مليون سهم بـ«مستشفى كليوباترا» بقيمة 296.9 مليون جنيه | أموال الغد
  https://www.akhbarak.net/news/details/49584000/4/تنفيذ-صفقة-على-18-36-مليون-سهم-بـ-مستشفى-كليوباترا-بقيمة-296-9-مليون-جنيه-أموال-الغد
  > أعلنت شركة مستشفى كليوباترا، تنفيذ صفقة على أسهمها المصدرة لعدد 18,363,853 سهمًا، بقيمة إجمالية بلغت 296.94 مليون جنيه. أوضحت الشركة، في إفصاح لبورصة مصر، أن الصفقة تم تنفيذها اليوم الأربعاء 2 ديسمبر 2026، في إطار نظام الإثابة والتحفيز للعاملين بالشركة.
## JUFO  (3 leads)
- Sat 26 Dec | جريدة البورصة | "جهينة" تراهن على التوسع فى قطاع الألبان
  https://alborsaanews.com/2026/12/26/2016225
  > تراهن شركة جهينة للصناعات الغذائية على تعزيز التكامل الرأسي بين الإنتاج الزراعي والحيواني والتصنيع، عبر خطة توسعية تستهدف زيادة الطاقة الإنتاجية وتأمين احتياجات مصانعها من اللبن الخام. وحصلت شركتها التابعة “إنماء للثروة الحيوانية” على تمويل بقيمة 1.73 مليار جنيه من البنك التجاري الدولي، لتطوير مزرعة الواحات البحرية وزيادة أعداد القطيع وإنشاء محلب جديد.
- Sat 26 Dec | TradingView | Juhayna Food Industries Market Cap – EGX:JUFO
  https://www.tradingview.com/symbols/EGX-JUFO/financials-market-cap/
  > Current and historical market cap As of Dec 27, 2026, Juhayna Food Industries market cap is 29.73 B EGP. It moves with the JUFO stock price and the number of shares outstanding — track both below alongside yearly changes to see what drives Juhayna Food Industries valuation.
- Sat 26 Dec | https://jeeltoday.com/ | لولوه الدوسري.. «جهينة الشعر» وقصيدة لا تختصرها الأصوات
  https://jeeltoday.com/لولوه-الدوسري-جهينة-الشعر-وقصيدة-لا/
  > كان أول جمهور للشاعرة لولوه الدوسري أمها ومعلماتها. في حفل التخرج، أرادت أن ترد لوالدتها بعض الجميل، فألقت قصيدة شكر. ألقت قصيدة «وطن عمري»، فأطلق عليها الشاعر حمد السعيد لقب «جهينة الشعر». حصلت على 44 درجة من لجنة التحكيم، وبقي التأهل معلقًا بأصوات الجمهور. (شاعر المليون) ولقب (جهينة الشعر)
## MFPC  (3 leads)
- Fri 25 Dec | آراب فاينانس | موبكو تقفز بأرباحها إلى 12.139 مليار جنيه بنهاية سبتمبر 2026
  https://www.arabfinance.com/ar/news/newdetails/موبكو-تقفز-بأرباحها-إلى-12-مليار-جنيه-بنهاية-سبتمبر-2026
  (page: only 13 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Thu 24 Dec | www.mltzm.com | موبكو وأبوقير للأسمدة يحققان ارتفاعات قوية في الأسهم بالبورصة اليوم
  https://www.mltzm.com/29289
  > موبكو وأبوقير للأسمدة يحققان ارتفاعات قوية في الأسهم بالبورصة اليوم شهدت الأسهم القيادية في البورصة المصرية تباينًا في أدائها خلال ختام تعاملات يوم الخميس، 24 ديسمبر 2026. تصدرت أسهم مصر لإنتاج الأسمدة «موبكو» وأبوقير للأسمدة وراية القابضة قائمة الارتفاعات.
- Thu 24 Dec | https://www.youlyou.com/ | موبكو وأبوقير للأسمدة يقودان ارتفاعات الأسهم الكبيرة بالبورصة اليوم
  https://www.youlyou.com/127980
  > 1- تصدر سهم مصر لإنتاج الأسمدة «موبكو» ارتفاعات الأسهم القيادية بالبورصة المصرية بنسبة 3.04% ليغلق عند 36.29 جنيه. 2- ارتفع سهم أبوقير للأسمدة والصناعات الكيماوية بنسبة 2.72% إلى 71.01 جنيه، تلاه سهم راية القابضة بارتفاع 2.41% إلى 5.94 جنيه. 3- سجل سهم إيديتا للصناعات الغذائية صعودا بنسبة 2.07% ليغلق عند 22.14 جنيه.
## EFIH  (4 leads)
- Sun 27 Dec | جريدة البورصة | اليوم.. نهاية حق توزيع 11.4 قرشًا لسهم "إي فاينانس"
  https://alborsaanews.com/2026/12/27/2016277
  > قررت إدارة البورصة أن ينتهي الحق في التوزيع النقدي لشركة إي فاينانس للاستثمارات المالية والرقمية، لحامل ومشتري السهم بنهاية جلسة اليوم 27 ديسمبر. ومن المقرر توزيع الكوبون رقم (20) بواقع 0.1136 جنيه للسهم الواحد اعتبارًا من الأربعاء 30 ديسمبر. [Figures on the page: consolidated; unaudited or preliminary; nine months; first half; attributable to shareholders. Check which one each figure is.]
- Sun 27 Dec | خبر صح | إي فاينانس تبحث توزيع أسهم مجانية وزيادة رأس المال ضمن خطة لتعزيز هيكلها الرأسمالي
  https://watan.khabars7.com/369815/إي-فاينانس-تبحث-توزيع-أسهم-مجانية-وزيادة-رأس-المال-ضمن-خطة-لتعزيز-هيكلها-الرأسمالي
  > تستعد شركة إي فاينانس للاستثمارات المالية والرقمية لعقد جمعية عامة غير عادية في 20 يناير 2027، لمناقشة عدد من القرارات المتعلقة بتطوير هيكل رأس المال، تشمل زيادة رأس المال المرخص به والمصدر والمدفوع، وإقرار توزيع أسهم مجانية على المساهمين، إلى جانب تخصيص جزء من الزيادة لنظام الإثابة والتحفيز.
- Sun 27 Dec | جريدة المال | إي فاينانس تدعو لجمعية عمومية لمناقشة زيادة رأس المال عبر أسهم مجانية
  https://almalnews.com/2156609/إي-فاينانس-تدعو-لجمعية-عمومية-لمناقشة-زيادة/
  > دعت شركة إي فاينانس للاستثمارات المالية والرقمية مساهميها لحضور اجتماع الجمعية العامة غير العادية، يوم 20 يناير 2027، لمناقشة تعديل رأس المال المرخص به، وزيادة رأس المال المصدر والمدفوع من الاحتياطيات الظاهرة بالقوائم المالية في 30 يونيو 2026. وأوضحت الشركة، في إخطار مرسل للبورصة المصرية، أن الزيادة المقترحة ستتم على مرحلتين؛
## EMFD  (1 leads)
- Fri 25 Dec | FilFan | نيكول سابا تغني بالنظارة لـ"إعمار مصر"
  https://www.filfan.com/galleries/17385
  (page: only 16 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## BQDC  (7 leads)
- Sun 27 Dec | مدار الساعة | المدعى عليهم: أردنيون.. أقامها: بنك القاهرة عمان (أسماء) | مدار الساعة
  https://alsaa.net/article/660954/المدعى-عليهم-أردنيون-أقامها-بنك-القاهرة-عمان-أسماء
  (page: only 31 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Sun 27 Dec | المصري اليوم | بنك القاهرة و«تيلدا» يتيحان الدفع بالهاتف دون بطاقة أو إنترنت
  https://www.almasryalyoum.com/news/details/4449500
  > بنك القاهرة و«تيلدا» يتيحان الدفع بالهاتف دون بطاقة أو إنترنت تعاون جديد فى سوق المدفوعات الرقمية يجمع «بنك القاهرة» وشركة «تيلدا»، عبر إتاحة خدمة «تيلدا باى» (Telda Pay) لتمكين عملاء الشركة من إجراء معاملات لا تلامسية بالهواتف الذكية العاملة بنظام «أندرويد»، دون استخدام البطاقة الفعلية أو الاتصال بالإنترنت، بما يسهّل التعاملات اليومية.
- Sat 26 Dec | الجريدة العقارية | بنك القاهرة يطرح قرضًا لتمويل عضوية الأندية يصل إلى 500 ألف جنيه.. تعرف على الشروط والأوراق المطلوبة
  https://www.aleqaria.com.eg/post/details/363410/بنك-القاهرة-يطرح-قرضًا-لتمويل-عضوية-الأندية-يصل-إلى-500-ألف-جنيه..-تعرف-على-الشروط-والأوراق-المطلوبة
  > أعلن بنك القاهرة إتاحة برنامج تمويلي مخصص لسداد قيمة عضويات الأندية الرياضية، بقروض تبدأ من 30 ألف جنيه وتصل إلى 500 ألف جنيه، مع فترات سداد تصل إلى 7 سنوات، بما يمنح العملاء فرصة الحصول على عضويات الأندية والاستفادة من خدماتها دون سداد كامل قيمتها دفعة واحدة.
## EGAL  (1 leads)
- Fri 25 Dec | اليوم السابع | سبقت الزمن.. مصر للألومنيوم سجلت في سبتمبر مبيعات أكتوبر بـ503 ملايين جنيه
  https://www.youm7.com/story/2026/12/26/سبقت-الزمن-مصر-للألومنيوم-سجلت-في-سبتمبر-مبيعات-أكتوبر-بـ503/7668545
  > أبدى الجهاز المركزي للمحاسبات استنتاجًا متحفظًا على القوائم المالية الدورية لشركة مصر للألومنيوم عن الفترة المنتهية في 30 سبتمبر 2026، بعد رصد عدد من الملاحظات المحاسبية، شملت إثبات إيرادات مبيعات بقيمة 503 ملايين جنيه عن شحنات تمت بعد انتهاء الفترة المالية، وعدم تقييم استثمارات في أسهم شركتين بالقيمة العادلة، فضلًا عن ملاحظات تتعلق بتكاليف الإنتاج ...
## EFID  (1 leads)
- Fri 25 Dec | TradingView | Edita Food Industries SAE Market Cap – EGX:EFID
  https://www.tradingview.com/symbols/EGX-EFID/financials-market-cap/
  > Current and historical market cap As of Dec 27, 2026, Edita Food Industries SAE market cap is 46.37 B EGP. It moves with the EFID stock price and the number of shares outstanding — track both below alongside yearly changes to see what drives Edita Food Industries SAE valuation.
## AAPL  (8 leads)
- Sat 26 Dec | Nasdaq | Taiwan Semiconductor (TSMC) Makes Chips for Nvidia, AMD, Apple, and Broadcom. Here's Why That's a Superpower.
  https://www.nasdaq.com/articles/taiwan-semiconductor-tsmc-makes-chips-nvidia-amd-apple-and-broadcom-heres-why-thats
  (page: did not load (TimeoutError))
- Sat 26 Dec | Benzinga | Why Apple Stock Is the Best-Performing Magnificent 7 Name of 2026
  https://www.benzinga.com/markets/equities/26/12/64441893/why-apple-stock-is-the-best-performing-magnificent-7-name-of-2026
  (page: did not load (403))
- Sat 26 Dec | Barron's | Apple Stock: 2027 Will Be a Product-Heavy Year
  https://www.barrons.com/articles/apple-stock-iphone-tech-ai-consumer-329d0bd1
  (page: did not load (401))
## MSFT  (8 leads)
- Sun 27 Dec | TradingView | Is Microsoft still growing its sales for NASDAQ:MSFT by chanceuponatrade
  https://www.tradingview.com/chart/MSFT/sAuQC46Q-Is-Microsoft-still-growing-its-sales/
  > The last label under this chart says Microsoft's sales grew 2.52 percent. Its own results said 19 percent. Here are Microsoft's September quarters, in billions of US dollars, each against the year before: - 2022: 50.1, up 11 percent. - 2023: 56.5, up 13 percent. - 2024: 65.6, up 16 percent.
- Sat 26 Dec | TIKR.com | Opinion: The Street Is “Massively Mispricing” Microsoft’s 2027 Growth, per Dan Niles. Time to Buy?
  https://www.tikr.com/blog/opinion-the-street-is-massively-mispricing-microsofts-2027-growth-per-dan-niles-time-to-buy
  > - Dan Niles says the Street is “massively mispricing” Microsoft’s 2027 growth, a week after JPMorgan named Microsoft and Palantir among its top picks for 2027. - Consensus expects about 19% revenue growth in fiscal 2027, matching the pace Microsoft just posted as Azure growth sped up to 48%.
- Sat 26 Dec | Simply Wall St | Microsoft (MSFT), What Is Behind The Fresh Attention?
  https://simplywall.st/stocks/us/software/nasdaq-msft/microsoft/news/microsoft-msft-what-is-behind-the-fresh-attention
  > Microsoft (MSFT) is back in focus after a string of AI heavy announcements, led by an expanded in vehicle partnership with Bosch that pushes its cloud models directly into cars. The fresh Bosch and other AI announcements arrive while Microsoft’s recent share price performance has cooled.
## NVDA  (8 leads)
- Sun 27 Dec | PrimeXBT | Nvidia Sits Over 40% Below Its High as 2027 Recovery Hinges on AI Sentiment
  https://primexbt.com/news/nvidia-sits-over-40-below-its-high-as-2027-recovery-hinges-on-ai-sentiment/
  > Nvidia stock is down over 40% from its all-time high. A Motley Fool analysis argues that a 2027 recovery depends on a shift in market sentiment toward AI. Nvidia has had a rough end to 2026, with its shares now more than 40% below their record.
- Sun 27 Dec | Seeking Alpha | Michael Burry flags Netflix growth concerns; favors Broadcom amid Nvidia woes (NFLX)
  https://seekingalpha.com/news/4686750-michael-burry-flags-netflixs-slowing-growth-favors-broadcom-amid-nvidia-woes
  (page: did not load (403))
- Sun 27 Dec | Stocks Down Under | Nvidia and Micron Stocks: 70%+ Earnings Growth in 2027?
  https://stocksdownunder.com/nvidia-micron-stocks-ai-earnings-growth-2027/
  > Nvidia and Micron Stocks Could Power the Next AI Rally Nvidia (NASDAQ:NVDA) and Micron Technology (NASDAQ:MU) could play a decisive role in the US stock market’s performance in 2027, with Wall Street forecasting another exceptional year of earnings growth for both semiconductor giants.
## AMZN  (8 leads)
- Sun 27 Dec | 24/7 Wall St. | Jeff Bezos Paid $10,000 for His Amazon Founder’s Stock. MacKenzie Scott Left Their Divorce With $38 Billion of It, Untaxed. The Same IRS Rule Leaves a 69-Year-Old Who Took 2,000 Shares in Hers With a
  https://247wallst.com/investing/2026/12/26/jeff-bezos-paid-10000-for-his-amazon-founders-stock-mackenzie-scott-left-their-divorce-with-38-billion-of-it-untaxed-the-same-irs-rule-leaves-a-69-year-old-who-took-2000-shares-in-hers/
  > Jeff Bezos Paid $10,000 for His Amazon Founder’s Stock. MacKenzie Scott Left Their Divorce With $38 Billion of It, Untaxed. The Same IRS Rule Leaves a 69-Year-Old Who Took 2,000 Shares in Hers With a $100,000 Tax Bill
- Sat 26 Dec | Investor's Business Daily | Dow Jones Futures: Will Market Extend Santa Claus Rally? Amazon, SpaceX, Visa Lead 10 Stocks Near Buy Points
  https://www.investors.com/market-trend/stock-market-today/dow-jones-futures-bullish-move-into-christmas-amazon-spacex-visa-near-buy-points/
  (page read: it never names the company, so probably not about it: skip)
- Sat 26 Dec | Blockonomi | Amazon.com Inc. (AMZN) Stock: Rises as Meta and OpenAI Talks Signal Major AI Commerce Shift
  https://blockonomi.com/amazon-com-inc-amzn-stock-rises-as-meta-and-openai-talks-signal-major-ai-commerce-shift/
  > - Amazon stock climbs 0.35% to $274.21 amid talks with Meta and OpenAI on shopping. - Amazon’s Instinct partnership opens its marketplace to external AI shopping agents. - Data sharing and commission disputes slow Amazon’s talks with Meta and OpenAI. - Amazon seeks to protect its advertising revenue as external AI shopping expands.
## GOOGL  (8 leads)
- Sat 26 Dec | BigGo Finance | Buffett's Berkshire Holds Both Apple and Alphabet. One Is 22 Times Earnings, the Other 36.
  https://finance.biggo.com/news/44d4402d-adf4-4f45-ae94-2dbd792c32e3
  > Buffett's Berkshire Holds Both Apple and Alphabet. One Is 22 Times Earnings, the Other 36. Berkshire Hathaway (BRKA) (BRKB) enters 2027 with two of the world's largest technology companies among its most significant equity positions, and the choice between them comes down largely to price.
- Sat 26 Dec | Yahoo Finance | Alphabet Could End 2026 in Red. Here’s What GOOGL Stock Investors Can Expect in 2027.
  https://finance.yahoo.com/markets/stocks/articles/alphabet-could-end-2026-red-163003457.html
  > Alphabet (GOOG) (GOOGL) has faced considerable selling pressure, with its stock declining about 30% from the 52-week high. The weakness followed its third-quarter earnings report, as concerns about moderating Google Search growth and mounting pressure on free cash flow affected investor confidence.
- Sat 26 Dec | Simply Wall St | Alphabet (GOOGL) Stock Could Be A Bargain After Heavy AI Spending
  https://simplywall.st/stocks/us/media/nasdaq-googl/alphabet/news/alphabet-googl-stock-could-be-a-bargain-after-heavy-ai-spend
  > Alphabet has delivered a powerful 3 year share price run in a period marked by heavy AI spending and sharp one day swings, which puts fresh focus on whether the current US$292.91 price is backed by the cash the business can generate over time.
## META  (8 leads)
- Sun 27 Dec | FinanceFeeds | Why Is Meta Stock Up? A 12% Run in Seven Sessions Into Christmas
  https://financefeeds.com/why-meta-stock-keeps-rising-into-christmas/
  > Meta Platforms rose 0.9% to $736.89 in Thursday’s shortened Christmas Eve session, moving with the large technology stocks that Reuters said lifted Wall Street, a day after the US and China agreed to extend their trade truce by six months. No Meta announcement explains the gain.
- Sun 27 Dec | 파이낸셜뉴스 | Nvidia, Apple, and Tesla Give Way to Amazon, MS, Alphabet, and Meta Platforms
  https://en.fnnews.com/news/202612271615553652
  > Wall Street has identified artificial intelligence (AI) hyperscalers — operators of large-scale cloud and computing infrastructure — as the new market leaders set to drive the U.S. stock market next year.
- Sun 27 Dec | FinanceFeeds | Anthropic Stock $157: Worth More Than Meta on 15% of Sales
  https://financefeeds.com/anthropic-ant-stock-157-sunday-worth-more-than-meta-on-15-percent-of-sales-bull-165-bear-138/
  > - December: up 47.53 percent from the 30 November close of $106.45 (our calculation from StockAnalysis daily prices). - Since the IPO: up 89.2 percent from the $83 offer price; the stock began trading on 19 November.
## TSLA  (8 leads)
- Sun 27 Dec | bloomingbit | Collapsed Tesla-SpaceX Merger Talks May Restart Next Year
  https://en.bloomingbit.io/feed/news/127430
  > - Gary Black said the current stock swap ratio between Tesla and SpaceX is about 2.5 times. - He said a deal could be completed if the terms offer three SpaceX shares for each Tesla share and a 20% premium.
- Sun 27 Dec | Yahoo Finance | Tesla Stock And 2 China Exposed Shares Worth A Closer Look
  https://finance.yahoo.com/markets/stocks/articles/tesla-stock-2-china-exposed-050954823.html
  > China's slowdown story is no longer a background worry, it is front-page material as bond yields touch record lows and local shares turn sharply red. That kind of stress in the world's second largest economy can reshape fortunes for exporters and luxury brands tied to Chinese demand, creating both sharp pitfalls and rare entry points.
- Sun 27 Dec | Livemint | US markets today: NVIDIA, Meta to Tesla — how Magnificent seven stocks performed in 2026 amid AI scrutiny
  https://www.livemint.com/market/stock-market-news/us-markets-today-nvidia-meta-to-tesla-how-magnificent-seven-stocks-performed-in-2026-amid-ai-scrutiny-11798294896688.html
  > US markets today: The Magnificent Seven stocks have witnessed a volatile year in 2026, as investor enthusiasm around artificial intelligence (AI) increasingly gave way to concerns over elevated valuations, massive capital expenditure, regulatory scrutiny and the time required to monetise AI investments.
## JPM  (8 leads)
- Sat 26 Dec | Pluang | JPMorgan Nasdaq Equity Premium Income ETF (JEPQ) Stock Price Today: $55.57
  https://pluang.com/en/asset/usstock/JEPQ/10956
  (page: did not load (403))
- Sat 26 Dec | TIKR.com | Jamie Dimon Warns “a Lot of Cards Are Canceled” Under Trump’s 10% Rate Cap. That’s Bad News for JPMorgan
  https://www.tikr.com/blog/jamie-dimon-warns-a-lot-of-cards-are-canceled-under-trumps-10-rate-cap-thats-bad-news-for-jpmorgan
  > - JPMorgan CEO Jamie Dimon said a 10% cap on credit card interest would cancel many cards and could leave his bank’s card business a third of its size. - JPMorgan’s Card Services & Auto unit brought in $28.2 billion of revenue in 2025.
- Sat 26 Dec | TIKR.com | AI Can “Transfer Your Account to the Cheapest Safe Provider,” per Naval Ravikant. That’s a Warning for JPMorgan
  https://www.tikr.com/blog/ai-can-transfer-your-account-to-the-cheapest-safe-provider-per-naval-ravikant-thats-a-warning-for-jpmorgan
  > - Naval Ravikant says AI will move people’s accounts to the cheapest safe provider, and Steve Eisman sees agents sweeping idle bank cash into money market funds. - That’s a warning for JPMorgan, whose retail deposits earned about $28 billion of margin in 2025 because customers leave their cash where it is.
## XOM  (8 leads)
- Sat 26 Dec | Simply Wall St | Papua LNG Approval Might Change The Case For Investing In ExxonMobil Stock
  https://simplywall.st/stocks/us/energy/nyse-xom/exxonmobil-holdings/news/papua-lng-approval-might-change-the-case-for-investing-in-ex
  > - ExxonMobil Holdings approved a final investment decision on the Papua LNG project in Papua New Guinea, targeting about 6 million tonnes of LNG per year through three trains linked to existing PNG LNG infrastructure, with startup guided for 2031 and a plan to support sizable local jobs, suppliers and government revenues.
- Sat 26 Dec | GuruFocus | Catholic Responsible Investments Equity Index Fund's ExxonMobil Holdings Corp(XOM) Holding History
  https://www.gurufocus.com/guru-portfolio/Catholic Responsible Investments Equity Index Fund/XOM
  (page: did not load (403))
- Sat 26 Dec | Kalkine Media | Exxon Mobil (NYSE:XOM) Stands Tall Over Every Energy Rival In The Value Ranking
  https://kalkinemedia.com/us/stocks/energy/exxon-mobil-nysexom-stands-tall-over-every-energy-rival-in-the-value-ranking
  > - Exxon Mobil leads energy stocks by a wide margin over Chevron. - Shell and TotalEnergies stand out with liquefied gas and power businesses.
## AVGO  (8 leads)
- Sun 27 Dec | Seeking Alpha | Michael Burry flags Netflix growth concerns; favors Broadcom amid Nvidia woes (NFLX)
  https://seekingalpha.com/news/4686750-michael-burry-flags-netflixs-slowing-growth-favors-broadcom-amid-nvidia-woes
  (page: did not load (403))
- Sun 27 Dec | astig.ph | Michael Burry buys Broadcom stock and calls it the winner as Nvidia’s reign fades
  https://astig.ph/michael-burry-broadcom-nvidia-ai-chip-2026/
  > Michael Burry, the investor made famous by his bet against the US housing market before the 2008 crisis, has a new favorite in the artificial intelligence chip trade, and it is not Nvidia.
- Sat 26 Dec | Nasdaq | Taiwan Semiconductor (TSMC) Makes Chips for Nvidia, AMD, Apple, and Broadcom. Here's Why That's a Superpower.
  https://www.nasdaq.com/articles/taiwan-semiconductor-tsmc-makes-chips-nvidia-amd-apple-and-broadcom-heres-why-thats
  (page: did not load (TimeoutError))
## BRK.B  (8 leads)
- Sun 27 Dec | AOL.com | Warren Buffett Wrote, "If You Wait for the Robins, Spring Will Be Over." History Says When the Stock Market Usually Bottoms in a Recession.
  https://www.aol.com/articles/warren-buffett-wrote-wait-robins-060301000.html
  > - The S&P 500 has typically bottomed about four and a half months before the end of a recession. - In the wake of the dot-com bubble, however, stocks continued falling well into the economic recovery. Warren Buffett was early when he made his case for buying stocks in the middle of the financial crisis.
- Sun 27 Dec | DollarsAndSense.sg | Why Warren Buffett Believes Leaving Too Much Money To Our Children Can Be A Bad Thing
  https://dollarsandsense.sg/warren-buffett-leaving-too-much-money-children/
  (page: did not load (403))
- Sun 27 Dec | The Statesman | The Art of Being Warren Buffett: An Agnostic Who Embodied a Universal Religious Ideal of Selfless Giving
  https://www.thestatesman.com/supplements/8thday/the-art-of-being-warren-buffett-an-agnostic-who-embodied-a-universal-religious-ideal-of-selfless-giving-1503679009.html
  > Warren Buffett spent a lifetime understanding the value of things. In an age increasingly obsessed with making machines more intelligent, his greatest lessons may concern what it means to be human. Warren Buffett was one such individual.
## WMT  (8 leads)
- Sat 26 Dec | Simply Wall St | Is Walmart (WMT) Priced For Perfection After Its Advertising Push?
  https://simplywall.st/stocks/us/consumer-retailing/nasdaq-wmt/walmart/news/is-walmart-wmt-priced-for-perfection-after-its-advertising-p
  > Walmart has delivered strong multi year gains for shareholders, yet the recent share price leaves a clear question for you as an investor. Are today's earnings enough to justify where the stock now trades?
- Sat 26 Dec | Yahoo Finance | Here's How Many Shares of Walmart You'd Need for $1,000 in Yearly Dividends
  https://finance.yahoo.com/markets/stocks/articles/heres-many-shares-walmart-youd-150502456.html
  > Not only has Walmart (NASDAQ:WMT) been a staple for millions of families around the world, but it has also been a staple for investors seeking reliable, consistent dividends. With a 0.81% yield (as of Dec. 22), Walmart doesn't jump off the page for income investors, but it's as dependable as they come.
- Sat 26 Dec | SSBCrack | Walmart Stock Costs About 3 Times as Much as Nvidia's for Every Dollar of Profit. Here's What I Think It's Worth.
  https://news.ssbcrack.com/walmart-stock-costs-about-3-times-as-much-as-nvidias-for-every-dollar-of-profit-heres-what-i-think-its-worth/
  > Walmart shares are trading at a substantial premium to Nvidia shares on several earnings measures, despite Nvidia’s much faster recent profit growth. Walmart’s stock was recently priced at about $124.71, or roughly 48 times its reported earnings over the previous four quarters.
## V  (8 leads)
- Sat 26 Dec | Investor's Business Daily | Dow Jones Futures: Will Market Extend Santa Claus Rally? Amazon, SpaceX, Visa Lead 10 Stocks Near Buy Points
  https://www.investors.com/market-trend/stock-market-today/dow-jones-futures-bullish-move-into-christmas-amazon-spacex-visa-near-buy-points/
  (page read: it never names the company, so probably not about it: skip)
- Sat 26 Dec | Investor's Business Daily | SpaceX, Visa Lead Five Stocks Near Buy Points
  https://www.investors.com/news/spacex-visa-lead-five-stocks-near-buy-points/
  > SpaceX (SPCX) and Visa (V) lead this weekend's watchlist of five stocks near buy points as the market stages a Santa Claus rally to close the year. Biogen (BIIB), Carnival (CCL) and Thermo Fisher Scientific (TMO) round out the list. Copyright ©2026 Investor's Business Daily, LLC.
- Sat 26 Dec | Seeking Alpha | Visa: A Never-Sell Stock, But I'd Wait For A Pullback (Rating Downgrade) (NYSE:V)
  https://seekingalpha.com/article/4979968-visa-a-never-sell-stock-but-id-wait-for-a-pullback-rating-downgrade
  (page: did not load (403))
## ORCL  (8 leads)
- Sun 27 Dec | TIKR.com | Micron’s “Great Earnings” Went Unrewarded Under AI Spending “Scrutiny.” Oracle’s 24% Week Says Memory Is the Real Worry
  https://www.tikr.com/blog/microns-great-earnings-went-unrewarded-under-ai-spending-scrutiny-oracles-24-week-says-memory-is-the-real-worry?ref=yahoofinance&tlnk=yf-261226-9fh9qr69
  > - Micron Technology (MU) reported record quarterly revenue of $63.61 billion, but its shares fell 6.2% the following day. - Oracle (ORCL) and Jabil (JBL) gained 24% and 34.3%, respectively, in the week through Dec. - Memory accounted for 46% of September-quarter systems revenue at Lam Research (LRCX).
- Sat 26 Dec | Stocktwits | DELL, HPE Stocks Lead S&P 500 Gains: Oracle’s $95B Capex Plan Lifts AI Stocks
  https://stocktwits.com/news-articles/markets/equity/dell-hpe-stocks-lead-s-and-p-500-gains-oracle-s-95-b-capex-plan-lifts-ai-stocks/cZtXFJxRBb2
  > Dell Technologies (DELL) and Hewlett Packard Enterprise (HPE) were the two biggest gainers in the S&P 500 in midday trade on Friday, with both hitting multi-month highs as the broader market rebounded from a four-session losing streak.
- Sat 26 Dec | TIKR.com | Oracle’s Cash Burn Ends Within “Another 10 Months,” per Jim Lebenthal. Michael Burry Thinks It Could Fail. Who’s Right?
  https://www.tikr.com/blog/oracles-cash-burn-ends-within-another-10-months-per-jim-lebenthal-michael-burry-thinks-it-could-fail-whos-right
  > - Jim Lebenthal said Oracle’s free cash flow won’t stay negative for more than about another 10 months, while Michael Burry said Oracle could fail if OpenAI collapses. - Analysts still expect negative free cash flow of $19.3 billion in fiscal 2028, so the consensus turn doesn’t come until fiscal 2029, after Lebenthal’s window closes. [Figures on the page: first half; one quarter. Check which one each figure is.]
## COST  (8 leads)
- Sun 27 Dec | Yahoo Finance | 3 Defensive Stocks for Sticky Inflation Including Costco Stock
  https://finance.yahoo.com/markets/stocks/articles/3-defensive-stocks-sticky-inflation-070700430.html
  (page read: it never names the company, so probably not about it: skip)
- Sun 27 Dec | Simply Wall St | How Tariff Refund Price Cuts At Costco Wholesale (COST) Has Changed Its Investment Story
  https://simplywall.st/stocks/us/consumer-retailing/nasdaq-cost/costco-wholesale/news/how-tariff-refund-price-cuts-at-costco-wholesale-cost-has-ch
  > - Costco Wholesale has applied approximately $489 million of tariff refunds and interest to reduce prices on everyday goods such as ground beef, toilet paper and vitamin supplements, with management presenting this as part of its long running effort to deliver stronger value for members.
- Sat 26 Dec | Allrecipes | I Asked 3 Italian Chefs What They Always Buy at Costco—Now I’m Changing My Shopping List
  https://www.allrecipes.com/chefs-favorite-italian-ingredients-to-buy-at-costco-12352823
  (page: did not load (403))
## NFLX  (8 leads)
- Sun 27 Dec | Seeking Alpha | Michael Burry flags Netflix growth concerns; favors Broadcom amid Nvidia woes (NFLX)
  https://seekingalpha.com/news/4686750-michael-burry-flags-netflixs-slowing-growth-favors-broadcom-amid-nvidia-woes
  (page: did not load (403))
- Sat 26 Dec | Simply Wall St | Did Slowing Engagement Just Shift Netflix's (NFLX) Investment Narrative?
  https://simplywall.st/stocks/us/media/nasdaq-nflx/netflix/news/did-slowing-engagement-just-shift-netflixs-nflx-investment-n
  > - Netflix ended 2026 with slowing engagement, reduced advertising guidance, content losses and job cuts, even as it secured future World Cup streaming rights. - Pressure from short-form rivals and social platforms is testing Netflix's ability to lean on pricing, ads and live sports rather than pure subscriber growth.
- Sat 26 Dec | The Globe and Mail | Netflix Has Fallen Behind Spotify. Is It Time to Switch Sides?
  https://www.theglobeandmail.com/investing/markets/stocks/WBD/pressreleases/9442980/netflix-has-fallen-behind-spotify-is-it-time-to-switch-sides/
  > Netflix Has Fallen Behind Spotify. Is It Time to Switch Sides? - Spotify earns the retirement slot over Netflix, winning growth and durability while Netflix wins valuation, and its stock has gained 6% while Netflix has lost 30%.
## INTC  (8 leads)
- Sat 26 Dec | FourWeekMBA | Intel CEO Tan Put In $45M of His Own; It’s Worth $74M Now
  https://fourweekmba.com/intel-ceo-lip-bu-tan-own-money-three-stock-purchases/
  (page: did not load (403))
- Sat 26 Dec | Pluang | Intel Corp (INTC) Stock Price Today: $57.07
  https://pluang.com/en/asset/usstock/INTC/10014
  (page: did not load (403))
- Sat 26 Dec | Yahoo Finance | Intel (INTC), Why Is This Fresh Development Drawing So Much Attention?
  https://finance.yahoo.com/markets/stocks/articles/intel-intc-why-fresh-development-180559703.html
  > The Trump administration's decision to take a 10% equity stake in Intel (INTC) has put the chipmaker in the middle of US industrial policy, raising fresh questions about political influence, capital allocation, and long term ownership risks.
## LLY  (8 leads)
- Sat 26 Dec | JournalArta | Eli Lilly revenue rises as obesity drug margins narrow
  https://journalarta.com/en/2026/12/26/eli-lillys-obesity-drug-sales-back-bull-case-as-margins-narrow/
  > Eli Lilly’s obesity drug sales back bull case as margins narrow Eli Lilly’s third-quarter revenue rose to $24.397 billion as demand for its obesity and diabetes medicines strengthened. Eli Lilly’s obesity drug business strengthened the bullish case as third-quarter revenue rose, but a narrower net margin challenged expectations of easy profit expansion.
- Sat 26 Dec | FourWeekMBA | Eli Lilly Stock (LLY) Is Up 25.6% in 2026; Profit, 51%
  https://fourweekmba.com/eli-lilly-stock-2026-up-25-6-percent-profit-up-51-percent/
  (page: did not load (403))
- Sat 26 Dec | AD HOC NEWS | Eli Lilly stock: Truist lifts target to $1,708, keeps Buy rating
  https://www.ad-hoc-news.de/boerse/news/corporate-news/eli-lilly-stock-truist-lifts-target-to-1-708-keeps-buy-rating/70701894
  > Eli Lilly stock drew a fresh analyst view on Monday, December 21, 2026, when Truist Securities raised its price target to 1,708 US dollars from 1,612 US dollars and retained a Buy rating. MT Newswires reported that the bank expects Lilly to move patients toward newer therapies as older products approach patent expiry.
Read 83 lead pages for you (logged in the research log); open a page only where the excerpt is not enough.
- No leads: ORAS, ALCN, EAST, AMOC, SKPC.
