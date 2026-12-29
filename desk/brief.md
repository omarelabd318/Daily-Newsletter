# Desk brief, Tuesday, December 29, 2026

Built by run_data.py. Work for the run, not for publication.

## Steps
- **intraday**: FAILED in 420s (GitHub Actions). STOPPED after 420s
    STOPPED after 420s
- **rates**: ok in 1s (GitHub Actions). Rates: VIX to 2026-12-28 (15.43); Treasury yields to 2026-12-28 (10-year 5.04%).
- **valuation**: FAILED in 240s (GitHub Actions). STOPPED after 240s
    STOPPED after 240s
- **movers**: ok in 132s (GitHub Actions). Market values: 21 of 39 updated
- **calendar**: ok in 234s (GitHub Actions). 2027-03-11 AVGO results  2027-01-31
- **indicators**: ok in 0s (GitHub Actions). indicators: 49 series; EGX30 mixed, RSI 49.9
- **fairvalue**: ok in 1s (GitHub Actions). fair value: 54 stocks, k 17.0%, median P/E 9.4; cheapest ENGC +117%, AMOC +93%, MASR +89%; dearest MOIN -61%, BTFH -62%, ARAB -76%
- **views**: ok in 0s (GitHub Actions). Views: nothing to change.
- **results**: ok in 52s (GitHub Actions). 
- **news**: ok in 106s (GitHub Actions). 
- **leads**: ok in 216s (GitHub Actions). 
- **sources**: english.mubasher.info: 47 failed, 0 needed a retry (fetch_intraday.py, fetch_valuation.py, fetch_movers.py); query2.finance.yahoo.com: 2 failed, 0 needed a retry (fetch_intraday.py); api.nasdaq.com: 29 failed, 0 needed a retry (fetch_intraday.py, fetch_valuation.py, fetch_movers.py); data.sec.gov: 7 failed, 0 needed a retry (results_due.py); news.google.com: 0 failed, 6 needed a retry.

## Since the last desk (2026-12-27, closes as of 2026-12-24)
- EGX sessions to cover: 2026-12-27, 2026-12-28. Flows still missing for: 2026-12-27, 2026-12-28 (add each to desk/flows.json, with its links).
- News leads reach back 3 days. Write the sections, stories and stock news across every session since the last desk, not only the latest one; the movers of the sessions in between are under "missed" below.

## What moved (latest close against the one before)
- EGX30 50,669.40 (-0.09%); EGX70 EWI 16,679.80 (-0.22%); USD/EGP 53.96 (+0.00%); Gold 21K 5,615.00 (-0.27%); Brent 88.35 (+0.15%); S&P 500 7,418.97 (-0.16%); Nasdaq 25,090.63 (-0.38%); Bitcoin 48,615.00 (+1.68%)
- Since the last desk's closes (2026-12-24): EGX30 -0.27%; EGX70 EWI +0.75%; USD/EGP -0.06%; Gold 21K -0.27%; Brent -2.54%; S&P 500 +0.55%; Nasdaq +0.25%
- Desk stocks that moved 3% or more (each needs its leads opened and a stock line in the research log): none.
- Trend and momentum worth a mention (description only, never a reason on its own):
    - CLHO: In a downtrend: below its 50-day average, which is below the 200-day; RSI 50, neither stretched nor washed out; momentum turned up today (MACD crossed its signal line).
    - EGAL: In a downtrend: below its 50-day average, which is below the 200-day; RSI 39, neither stretched nor washed out; the 50-day average crossed below the 200-day 3 sessions ago; momentum turned up today (MACD crossed its signal line).
    - JUFO: In a downtrend: below its 50-day average, which is below the 200-day; RSI 40, neither stretched nor washed out; momentum turned up today (MACD crossed its signal line).

## Movers that still need a reason (top five each way, 5% or more)
- EGX MHOT (Misr Hotels) +6.2%; EGX SAIB (Societe Arabe Internationale de Banque) +19.8% on 2026-12-27 (missed: set egx/missed/t=SAIB/why, source, url); EGX ICID (International Company for Investment & Development) +17.3% on 2026-12-27 (missed: set egx/missed/t=ICID/why, source, url); EGX SNFC (Sharkia National Food) +10.1% on 2026-12-27 (missed: set egx/missed/t=SNFC/why, source, url); EGX COSG (Cairo Oils & Soap) +8.6% on 2026-12-27 (missed: set egx/missed/t=COSG/why, source, url); EGX DOMT (Arabian Food Industries) +7.0% on 2026-12-27 (missed: set egx/missed/t=DOMT/why, source, url); US MAAS (Maase) -16.3%; US QNT (Quantinuum) -7.3%; US MRNA (Moderna) -6.4%; US CBRS (Cerebras Systems) -5.1%

Leads for them (open before using; never guess a reason):
```
EGX: Mubasher's list failed (HTTP Error 401: Unauthorized); reading the session from TradingView
EGX: 2026-12-28 (TradingView's previous closes, read during the next session; Mubasher's list refused), 187 stocks
EGX week and month: EGX stocks trading at least EGP 1m a day on average (201)
US: 2026-12-28, 847 companies
US week and month: US companies worth $10bn or more (846)
EGX30 heatmap: 2026-12-28, 31 members
US heatmap: 2026-12-28, 100 members
Market values: 21 of 39 updated

# EGX 2026-12-28
(then the movers of earlier sessions the desk did not cover: missed)
## MHOT +6.2%  Misr Hotels
- no headlines found
## GIHD +4.5%  Gharbia Islamic Housing Development
- no headlines found
## RUBX +4.5%  Rubex International for Plastic & Acrylic Manufacturing
- no headlines found
## RAYA +4.2%  Raya Holding for Financial Investments
- no headlines found
## PHGC +3.9%  Premium Healthcare Group
- no headlines found
## MOSC -4.4%  Misr Oils & Soap
- Sun 27 Dec | TradingView | Misr Oils & Soap Co. Market Cap – EGX:MOSC
  https://www.tradingview.com/symbols/EGX-MOSC/financials-market-cap/
## SNFC -3.5%  Sharkia National Food
- no headlines found
## HALN -3.5%  MNT-Halan
- no headlines found
## KABO -3.5%  El Nasr Clothing & Textiles
- no headlines found
## UEFM -3.5%  Upper Egypt Flour Mills
- no headlines found
## SAIB +19.8%  Societe Arabe Internationale de Banque  (missed session 2026-12-27)
- no headlines found
## ICID +17.3%  International Company for Investment & Development  (missed session 2026-12-27)
- Fri 25 Dec | TradingView | International Company for Investment & Development Market Cap – EGX:ICID
  https://www.tradingview.com/symbols/EGX-ICID/financials-market-cap/
  (page: only 56 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## SNFC +10.1%  Sharkia National Food  (missed session 2026-12-27)
- no headlines found
## COSG +8.6%  Cairo Oils & Soap  (missed session 2026-12-27)
- Sun 27 Dec | AD HOC NEWS | Cairo Oils & Soap stock: Qorra raises stake on December 23
  https://www.ad-hoc-news.de/boerse/news/nebenwerte/cairo-oils-und-soap-stock-qorra-raises-stake-on-december-23/70703541
  > On December 23, 2026, Mohamed Ayman Kamal El-Din Mohamed Abdel Khalek Qorra bought 8,450,961 Cairo Oils & Soap shares for 13.744 million Egyptian pounds. The disclosure, published by the Egyptian Exchange on December 24, 2026, said his direct holding rose from 3.61 percent to 4.96 percent.
## DOMT +7.0%  Arabian Food Industries  (missed session 2026-12-27)
- no headlines found

# US 2026-12-28
## DLTR +4.3%  Dollar Tree
- Mon 28 Dec | GuruFocus | Dollar Tree (DLTR) Up 4.3%: GF Value $122.25 vs $153.58
  https://www.gurufocus.com/news/9273482/dollar-tree-dltr-up-43-gf-value-12225-vs-15358
- Mon 28 Dec | MarketWatch | Dollar Tree Inc. stock outperforms competitors on strong trading day
  https://www.marketwatch.com/data-news/dollar-tree-inc-stock-outperforms-competitors-on-strong-trading-day-9fb174da-f979030f8121
- Mon 28 Dec | Dengarden | 5 Dollar Tree Finds That Look Way More High-End Than They Are
  https://dengarden.com/design/dollar-tree-finds-look-high-end
- Mon 28 Dec | Barron's | Target and Dollar Tree Stocks Rise. Retailers Buck the Market Selloff.
  https://www.barrons.com/articles/target-dollar-tree-best-buy-retail-stocks-5a3c22d6
## BSP +4.2%  Bending Spoons S.p.A
- Mon 28 Dec | MarketBeat | Bending Spoons (NASDAQ:BSP) Shares Climb 3.9% - Should You Buy?
  https://www.marketbeat.com/instant-alerts/price-bending-spoons-nasdaq-bsp-shares-climb-39-should-you-buy-2026-12-28/
- Mon 28 Dec | MarketBeat | Top Bending Spoons (BSP) Competitors 2026
  https://www.marketbeat.com/stocks/NASDAQ/BSP/competitors-and-alternatives/
- Sun 27 Dec | Seeking Alpha | Bending Spoons: A Big Bet On Future Acquisitions
  https://seekingalpha.com/article/4980423-bending-spoons-a-big-bet-on-future-acquisitions
## LRCX +3.8%  Lam Research
- Tue 29 Dec | AD HOC NEWS | Lam Research stock EUR 175.56, up 2.53% before Xetra
  https://www.ad-hoc-news.de/boerse/news/vorboerse/lam-research-stock-eur-175-56-up-2-53-prozent-before-xetra/70708582
- Tue 29 Dec | Crypto Briefing | Lam Research’s Indian silicon parts plant gains special economic zone status
  https://cryptobriefing.com/lam-research-india-silicon-parts-sez/
- Tue 29 Dec | Quantisnow | ASML and Lam lead chip equipment rally on Greenland rare earths plan
  https://www.quantisnow.com/reports/2026-12-28/post-market
- Mon 28 Dec | MarketBeat | Lam Research (NASDAQ:LRCX) Shares Up 3.8% - Here's Why
  https://www.marketbeat.com/instant-alerts/price-lam-research-nasdaq-lrcx-shares-up-38-heres-why-2026-12-28/
## GFS +3.6%  GlobalFoundries
- Mon 28 Dec | Investing.com South Africa | GlobalFoundries legal chief sells $12,679 in stock
  https://za.investing.com/news/stock-market-news/globalfoundries-legal-chief-sells-12679-in-stock-93CH-4644612
- Mon 28 Dec | Investing.com India | Form 4 GlobalFoundries Inc: Samak L. Azar (CLO) For: 24 December
  https://in.investing.com/news/stock-market-news/form-4-globalfoundries-inc-samak-l-azar-clo-for-24-december-93CH-5773979
- Mon 28 Dec | StockTitan | GlobalFoundries Chief Legal Officer Azar Sells 335 Shares
  https://www.stocktitan.net/sec-filings/GFS/form-4-global-foundries-inc-insider-trading-activity-c07c81748e51.html
- Mon 28 Dec | Traders Union | GlobalFoundries shares gain over 3% amid persistent downtrend and technical resistance
  https://tradersunion.com/news/stocks/show/4889669-globalfoundries-rises-3-22percent-today/
## DG +3.5%  Dollar General
- Tue 29 Dec | The Globe and Mail | Can Dollar General's AI Investments Unlock New Productivity Gains?
  https://www.theglobeandmail.com/investing/markets/stocks/TGT-N/pressreleases/9456451/can-dollar-general-s-ai-investments-unlock-new-productivity-gains/
- Tue 29 Dec | MarketBeat | Dollar General (NYSE:DG) EVP Tracey Herrmann Sells 6,000 Shares of Company Stock
  https://www.marketbeat.com/instant-alerts/insider-dollar-general-nyse-dg-evp-tracey-herrmann-sells-6000-shares-of-company-stock-2026-12-28/
- Mon 28 Dec | Investing.com | Dollar General evp Tracey Herrmann sells $841,311 in stock
  https://www.investing.com/news/insider-trading-news/dollar-general-evp-tracey-herrmann-sells-841311-in-stock-93CH-5105390
- Mon 28 Dec | Investing.com India | Form 4 Dollar General Corp: Tracey N. Herrmann (EVP, Store Operations) For: 24 December
  https://in.investing.com/news/stock-market-news/form-4-dollar-general-corp-tracey-n-herrmann-evp-store-operations-for-24-december-93CH-5774226
## MAAS -16.3%  Maase
- Mon 28 Dec | GuruFocus | Maase (MAAS) Down 16.3%: GF Value $0.02 vs $20.33
  https://www.gurufocus.com/news/9273503/maase-maas-down-163-gf-value-002-vs-2033
  (page: did not load (403))
- Mon 28 Dec | Business Upturn | US Stock Movers: Netlist Surges 17% While Maase Tumbles on Monday
  https://businessupturn.com/usa/money/us-markets/us-stock-movers-netlist-surges-17-while-maase-tumbles-on-monday/
  > US equities closed out Monday's post-Christmas session with a mixed bag of sharp moves across a range of sectors, as thin holiday-week trading amplified both gains and losses. Leading the charge to the upside, memory technology firm Netlist, Inc. (NLST) surged 17.04% to close at $6.25, topping the day's gainers.
- Mon 28 Dec | Barron's | U.S. Markets Declined Monday; Maase Posted Biggest Loss
  https://www.barrons.com/articles/u-s-markets-declined-monday-maase-posted-biggest-loss-1120408f
  (page: did not load (401))
- Mon 28 Dec | GuruFocus | Maase (MAAS) Stock Drops 13.6% Today
  https://www.gurufocus.com/news/9273301/maase-maas-stock-drops-136-today
  (page: did not load (403))
## QNT -7.3%  Quantinuum
- Mon 28 Dec | scanx.trade | Quantinuum shares rise 10% as NSA urges post-quantum security
  https://scanx.trade/stock-market-news/companies/quantinuum-shares-rise-10-nsa-urges-post-quantum-security/57853751
  > Quantinuum shares rise 10% as NSA urges post-quantum security - Quantinuum shares rose 10.48% to $48.60 following an NSA directive on post-quantum cryptography. - The NSA urged immediate adoption of CNSA 2.0 standards to protect against quantum threats.
- Mon 28 Dec | MarketBeat | Quantinuum (NASDAQ:QNT) Stock Price Down 8.7% - Here's Why
  https://www.marketbeat.com/instant-alerts/price-quantinuum-nasdaq-qnt-stock-price-down-87-heres-why-2026-12-28/
  (page: did not load (403))
- Mon 28 Dec | CryptoRank | Quantinuum Inc. Tokenized Stock (Coinbase): Funding, Investors, Team and Key Events
  https://cryptorank.io/price/quantinuum-inc-tokenized-stock-coinbase
  (page: did not load (403))
- Sat 26 Dec | Nasdaq | Down 25% and 50%, Quantum Computing Leaders Quantinuum and IonQ Could Be Worth This Much by Year-End 2027
  https://www.nasdaq.com/articles/down-25-and-50-quantum-computing-leaders-quantinuum-and-ionq-could-be-worth-much-year-end
  (page: did not load (TimeoutError))
## MRNA -6.4%  Moderna
- Tue 29 Dec | FXLeaders | Blair Maintains Moderna Rating on Propionic Trial, MRNA Stock Dives Toward Support
  https://www.fxleaders.com/news/2026/12/28/blair-maintains-moderna-rating-on-propionic-trial-mrna-stock-dives-toward-support/
  > Blair Maintains Moderna Rating on Propionic Trial, MRNA Stock Dives Toward Support Moderna fell 7% despite positive results from mRNA-3927 trial, leaving the stock approaching $230 support while William Blair maintained its Market Perform rating and highlighted the broader potential of the company’s mRNA platform.
- Tue 29 Dec | Howl.Link | Moderna Hits A Wall Before 2027 After An 858% Run - TalkMarkets
  https://t.co/xSXY8nlLjf
  (page: only 0 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Tue 29 Dec | The Globe and Mail | Moderna Inc. (MRNA) Analysts Diverge on Outlook
  https://www.theglobeandmail.com/investing/markets/stocks/MRNA/pressreleases/9459861/moderna-inc-mrna-analysts-diverge-on-outlook/
  (page: did not load (403))
- Mon 28 Dec | Barron's | Nvidia, Critical Metals, Moderna, Coinbase, Carnival, and More Stocks That Explain Today’s Market
  https://www.barrons.com/articles/stock-movers-f504e840
  (page: did not load (401))
## CBRS -5.1%  Cerebras Systems
- Tue 29 Dec | Yahoo Finance | Why Cerebras Systems (CBRS) is Getting Dumped Ahead of 2027
  https://finance.yahoo.com/markets/stocks/articles/why-cerebras-systems-cbrs-getting-025759400.html
  > (NASDAQ:CBRS) is one of the 10 Stocks Investors Are Dumping Ahead of 2027. Cerebras Systems shed 5.15 percent on Monday to finish at $124.55, following reports that OpenAI—one of its largest revenue generators—is falling short of its fourth-quarter revenue goals. Pessimism spilled over to Cerebras Systems Inc.
- Mon 28 Dec | MarketBeat | Cerebras Systems (NASDAQ:CBRS) Stock Falls 5.1% - What's Next?
  https://www.marketbeat.com/instant-alerts/price-cerebras-systems-nasdaq-cbrs-stock-falls-51-whats-next-2026-12-28/
  (page: did not load (403))
- Mon 28 Dec | StockTitan | Cerebras Systems Officer Sean Lie Proposes 60K-Share Sale | CBRS SEC Filing - Form 144
  https://www.stocktitan.net/sec-filings/CBRS/144-cerebras-systems-inc-sec-filing-49c468219555.html
  > Cerebras Systems Officer Sean Lie Proposes 60K-Share Sale Sentiment and the balance of points Rhea-AI Sentiment reads the wording of the document, how positive or negative its language is on a 1 to 5 scale.
- Mon 28 Dec | The Motley Fool | How to Buy Cerebras Stock (CBRS) in 2026
  https://www.fool.com/investing/how-to-invest/stocks/how-to-invest-in-cerebras-stock/
  > With one of the most highly anticipated initial public offerings (IPOs) in 2026 now complete, Cerebras (CBRS -5.78%) stock has become one of the latest artificial intelligence (AI) stocks available to investors. Cerebras is a leading provider of AI platforms for a range of applications, including generative AI.
## ASTS -4.8%  AST SpaceMobile
- Tue 29 Dec | FourWeekMBA | AST SpaceMobile Stock (ASTS): Cash Earns $327,000 a Day
  https://fourweekmba.com/ast-spacemobile-stock-asts-cash-earns-327000-a-day-interest/
- Mon 28 Dec | MarketBeat | AST SpaceMobile (NASDAQ:ASTS) Shares Down 4.8% - Here's What Happened
  https://www.marketbeat.com/instant-alerts/price-ast-spacemobile-nasdaq-asts-shares-down-48-heres-what-happened-2026-12-28/
- Mon 28 Dec | GuruFocus | AST SpaceMobile (ASTS) Falls 4.8%, GF Score 49/100
  https://www.gurufocus.com/news/9273509
- Mon 28 Dec | TIKR.com | Hennessy Sees AST SpaceMobile’s Government Business Alone at $2.4 Billion to $4.4 Billion a Year. Time to Buy?
  https://www.tikr.com/blog/hennessy-sees-ast-spacemobiles-government-business-alone-at-2-4-billion-to-4-4-billion-a-year-time-to-buy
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
- Changed since the last run: PHAR -3% -> -3% (medium -> low); MHOT new at -21%. Dropped out: TALM, VALU.
- Figures to check before trusting (a P/E under 3 or upside above 80%): ENGC (P/E 5.1, +117%), AMOC (P/E 4.2, +93%), MASR (P/E 4.6, +89%).
- Notes more than a month old: MASR, EXPA, MFPC, ORHD, EGAL, ABUK, COMI, PHDC, FWRY, ALCN, SWDY, EFIH, BTFH, CLHO, RMDA, JUFO, TMGH, ETEL, HRHO, CANA, MOIN.
- In the ten cheapest or dearest with no note: ENGC, ORWE, EMFD, ARCC, SCEM, PRDC, MTIE, ZMID, MHOT, AMIA, ARAB.

## Due today
- Nothing beyond the daily steps.

## News leads by stock (stock_news.py; all leads for stocks that moved 2% or more, three for the rest)
News leads for the last 3 days, 2026-12-29. Open each story before using it.
## COMI  (8 leads)
- Mon 28 Dec | بنكي | حصاد البنك التجاري الدولي-CIB 2026
  https://www.bankygate.com/Keyword/96426
  (page: only 11 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Mon 28 Dec | بنكي | حصاد CIB في 2026 .. بنك مصري الهوية عابر للقارات
  https://www.bankygate.com/204652
  > شهد البنك التجاري الدولي – مصر (CIB)، أكبر بنك قطاع خاص في القطاع المصرفي المصري، خلال عام 2026 مجموعة من التطورات المهمة على مستوى أنشطته المصرفية، شملت إطلاق منتجات ادخارية جديدة، وتطوير البطاقات الائتمانية وحلول الدفع الإلكتروني، والتوسع في الخدمات الرقمية، إلى جانب تعزيز دوره في تمويل الشركات والمشروعات الكبرى، ودعم مبادرات الاستدامة والمسؤولية المجتمعية. [Figures on the page: standalone; unaudited or preliminary; nine months. Check which one each figure is.]
- Mon 28 Dec | بنكي | التجاري الدولي CIB بنك مصري الهوية عابر للقارات
  https://www.bankygate.com/204651
  > - صانع الفارق في «CIB».. هشام عز العرب شخصية العام المصرفية 2026 يقود «التجاري الدولي» من التثبيت القيادي إلى آفاق العالمية
## TMGH  (3 leads)
- Mon 28 Dec | بوابة مولانا | سحر طلعت مصطفى ترفض رد وزارة السياحة وتصفه بعدم كفاية الرقابة البرلمانية
  https://mwlana.com/details/558626/
  > رفضت النائبة سحر طلعت مصطفى رئيسة لجنة السياحة والطيران المدني بمجلس النواب ما قدمته وزارة السياحة من ردود بشأن طلبات إحاطة وشكاوى مرتبطة بملفات التسكين والتفويج والالتزامات التعاقدية، معتبرة أن المستندات المعروضة لا تكفي للرقابة البرلمانية ولا تجيب بوضوح عن أسئلة النواب.
- Mon 28 Dec | نيوز رووم | سحر طلعت مصطفى : مصر تستهدف جذب 30 مليون سائح بحلول 2030.. و50 ألف غرفة فندقية قيد الإنشاء
  https://newsroom.info/503024
  > سحر طلعت مصطفى : مصر تستهدف جذب 30 مليون سائح بحلول 2030.. و50 ألف غرفة فندقية قيد الإنشاء
- Mon 28 Dec | سي نيوز | فرصة الأسبوع: عروض طلعت مصطفى بمقدم 1.4% وتقسيط يصل إلى 16 عاماً في «ذا سباين»
  https://www.cnewsarab.com/فرصة-الأسبوع-عروض-طلعت-مصطفى-بمقدم-1-4-وت/
  > عروض طلعت مصطفى تتصدر المشهد العقاري هذا الأسبوع بأرقام يصعب تجاهلها: مقدم يبدأ من 1.4 في المئة في مشروع «ذا سباين»، وفترات سداد تصل إلى 16 عاماً، وفي «شرم باي» فيلات بمقدم يبدأ من 2 في المئة وسداد يصل إلى 10 سنوات، وهي أطول مدة تقسيط معروضة في السوق المصرية حتى الآن، وأقل مقدم على ... [Figures on the page: nine months; one quarter. Check which one each figure is.]
## ETEL  (7 leads)
- Tue 29 Dec | متن نيوز | الاستعلام عن فاتورة التليفون الأرضي WE يناير 2027.. الخطوات والرابط الرسمي ووسائل الدفع
  https://www.matnnews.com/321770
  > الاستعلام عن فاتورة التليفون الأرضي WE يناير 2027.. الخطوات والرابط الرسمي ووسائل الدفع يزداد بحث المواطنين عن فاتورة التليفون الأرضي لشهر يناير 2027، بالتزامن مع اقتراب موعد إصدار الفاتورة الجديدة، ورغبة عملاء الشركة المصرية للاتصالات WE في معرفة قيمة المستحقات وطرق الاستعلام والسداد، لتجنب التأخر في الدفع أو التعرض لإجراءات تقييد الخدمة.
- Mon 28 Dec | الحق والضلال | 200 جيجا في أقل من 24 ساعة.. عميل WE يطالب بكشف تفاصيل استهلاك باقته
  https://www.christian-dogma.com/2309704
  > شكوى بشأن احتساب استهلاك الإنترنت المنزلي 200 جيجا في أقل من 24 ساعة.. عميل WE يطالب بكشف تفاصيل استهلاك باقته
- Sun 27 Dec | القاهرة 24 | وفاة والد تامر المهدي الرئيس التنفيذي للشركة المصرية للاتصالات.. وصلاة الجنازة غدًا بالتجمع الخامس
  https://www.cairo24.com/2555118
  > وفاة والد تامر المهدي الرئيس التنفيذي للشركة المصرية للاتصالات.. وصلاة الجنازة غدًا بالتجمع الخامس توفي والد المهندس تامر المهدي، العضو المنتدب والرئيس التنفيذي للشركة المصرية للاتصالات، ومن المقرر إقامة صلاة الجنازة غدًا الاثنين، 28 ديسمبر 2026، عقب صلاة الظهر، بمسجد فاطمة الشربتلي في التجمع الخامس.
## SWDY  (8 leads)
- Tue 29 Dec | جريدة المال | الكهرباء تفاوض السويدي والنصر وXD Egmac لتوريد 62 محولًا جديدًا
  https://almalnews.com/2157093/الكهرباء-تفاوض-السويدي-والنصر-وXD-Egmac-لتوريد/
  (page: only 54 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Mon 28 Dec | بوابة دار الهلال | هيئة قناة السويس ومؤسسة السويدي إليكتريك توقعان توقيع مذكرة تفاهم للتعاون في مجالات التدريب الفني والتأهيل
  https://darelhilal.com/News/3373148.aspx
  (page: did not load (403))
- Mon 28 Dec | بوابة أخبار اليوم الإلكترونية | شراكة بين قناة السويس والسويدي إليكتريك لتأهيل كوادر الصناعات البحرية
  https://akhbarelyom.com/news/newdetails/4929791/1/شراكة-بين-قناة-السويس-والسويدي-إليكتريك-
  > وقّعت هيئة قناة السويس ومؤسسة السويدي إليكتريك مذكرة تفاهم للتعاون في تطوير منظومة التدريب الفني والتأهيل المهني، وإعداد كوادر بشرية مؤهلة لمواكبة التطور التكنولوجي واحتياجات سوق العمل، بما يدعم خطط الهيئة لتحديث مراكز التدريب المهني وتعزيز قدراتها في مجالات الصناعة البحرية والخدمات اللوجستية.
## FWRY  (6 leads)
- Mon 28 Dec | بوابة التكنولوجيا المالية | «فوري» تتعاون مع «يونيون إير» لتقديم حلول التحصيل النقدي وقبول المدفوعات والاستثمار
  https://www.fintechgate.net/261316
  > الشراكة تستهدف تحسين إدارة السيولة «فوري» تتعاون مع «يونيون إير» لتقديم حلول التحصيل النقدي وقبول المدفوعات والاستثمار أعلنت شركة «فوري» عن توقيع اتفاقية شراكة مع مجموعة «يونيون إير»، إحدى المجموعات الرائدة في صناعة الأجهزة المنزلية، لدعم عملياتها المالية من خلال تقديم مجموعة من الحلول المالية والرقمية المتكاملة، تشمل خدمات التحصيل النقدي وقبول المدفوعات وحلول الاستثمار.
- Mon 28 Dec | اليوم السابع | رجال الأعمال يراهنون على فوري ومصر الجديدة ويتخارجون من بنيان وإم إم جروب
  https://www.youm7.com/story/2026/12/28/رجال-الأعمال-يراهنون-على-فوري-ومصر-الجديدة-ويتخارجون-من-بنيان/7671170
  > شهدت جلسة تداول البورصة المصرية، أمس الأحد، تنفيذ 21 عملية على أسهم الشركات المقيدة، من جانب الداخليين والمساهمين الرئيسيين والمجموعات المرتبطة بهم، تنوعت بين الشراء والبيع، وفقًا لبيانات تعاملات الداخليين المعلنة. 5 ملايين سهم شراء في العربية لإدارة الأصول
- Mon 28 Dec | بنكي | البنك الأهلي المصري ينظم ورشتي عمل لفرق «جيديا» و«فوري» لتعزيز أمان المدفوعات ومواجهة مخاطر الاحتيال
  https://www.bankygate.com/204613
  > نظم قطاع مخاطر نقاط البيع والتجارة الإلكترونية بمجموعة مخاطر التجزئة المصرفية في البنك الأهلي المصري، برئاسة محمد عيسى، ورشتي عمل متخصصتين لفرق العمل بشركتي جيديا (Geidea) وفوري (Fawry)، وذلك في إطار جهود البنك المستمرة لتعزيز الوعي بمخاطر أنشطة التجار لدى شركات ميسري الدفع ومقدمي الخدمات، وترسيخ أمان منظومة المدفوعات الإلكترونية.
## ABUK  (1 leads)
- Mon 28 Dec | كورة بلس | أحمد مجدي كهربا يتقدم بالهدف الأول للمقاولون العرب في شباك أبوقير للأسمدة
  https://koraplus.com/video/142250/أحمد-مجدي-كهربا-يتقدم-بالهدف-الأول-للمقاولون-العرب-في-شباك
  (page: only 53 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## HRHO  (1 leads)
- Mon 28 Dec | AD HOC NEWS | EFG Holding stock: EFG Hermes arranges EGP 5 billion bond issue on December 20, 2026
  https://www.ad-hoc-news.de/boerse/news/nebenwerte/efg-holding-stock-efg-hermes-arranges-egp-5-billion-bond-issue-on-december-20-2026/70703602
  > EFG Holding's investment-banking arm EFG Hermes arranged saib Bank's first bond issue, completed on December 20, 2026, according to Forbes Middle East. The transaction raised 5 billion Egyptian pounds and was structured as a single tranche with a three-year maturity. EFG Hermes expands debt-market role
## CLHO  (1 leads)
- Sun 27 Dec | AD HOC NEWS | Cleopatra Hospitals stock adds Gypto Pharma protocol on December 21, 2026
  https://www.ad-hoc-news.de/boerse/news/nebenwerte/cleopatra-hospitals-stock-adds-gypto-pharma-protocol-on-december-21-2026/70703570
  > Cleopatra Hospitals Group signed a cooperation protocol with Gypto Pharma on December 21, 2026, according to Al Mal News. The agreement is intended to expand cooperation between Egypt's pharmaceutical industry and private healthcare providers. The protocol covers pharmaceutical products and biological treatment solutions for patients at Cleopatra Hospitals facilities. Cleopatra Hospitals business profile
## JUFO  (2 leads)
- Sat 26 Dec | جريدة البورصة | "جهينة" تراهن على التوسع فى قطاع الألبان
  https://alborsaanews.com/2026/12/26/2016225
  > تراهن شركة جهينة للصناعات الغذائية على تعزيز التكامل الرأسي بين الإنتاج الزراعي والحيواني والتصنيع، عبر خطة توسعية تستهدف زيادة الطاقة الإنتاجية وتأمين احتياجات مصانعها من اللبن الخام. وحصلت شركتها التابعة “إنماء للثروة الحيوانية” على تمويل بقيمة 1.73 مليار جنيه من البنك التجاري الدولي، لتطوير مزرعة الواحات البحرية وزيادة أعداد القطيع وإنشاء محلب جديد.
- Sat 26 Dec | TradingView | Juhayna Food Industries Market Cap – EGX:JUFO
  https://www.tradingview.com/symbols/EGX-JUFO/financials-market-cap/
  > Current and historical market cap As of Dec 29, 2026, Juhayna Food Industries market cap is 29.73 B EGP. It moves with the JUFO stock price and the number of shares outstanding — track both below alongside yearly changes to see what drives Juhayna Food Industries valuation.
## ALCN  (8 leads)
- Mon 28 Dec | بوابة بلوم | استثمارات الإسكندرية لتداول الحاويات Archives - Bloom Gate
  https://bloom-gate.com/tag/استثمارات-الإسكندرية-لتداول-الحاويا/
  (page: only 21 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Mon 28 Dec | بالبلدي | بالبلدي : 7.82 مليار جنيه أرباحًا مستهدفة.. الإسكندرية لتداول الحاويات تعتمد
  https://belbalady.net/7743630
  > اعتمد مجلس إدارة شركة الإسكندرية لتداول الحاويات والبضائع، الموازنة التقديرية لعام 2027 مستهدفا تداول 1.120 مليون حاوية موزعة بين 1.068 مليون حاوية تجارة خارجية، ونحو 52.022 حاوية ترانزيت.
- Mon 28 Dec | الأسبوع | 7.82 مليار جنيه أرباحًا مستهدفة.. الإسكندرية لتداول الحاويات تعتمد موازنة 2027
  https://www.elaosboa.com/3069668/
  (same wording as the بالبلدي story above: one source, not two)
## MFPC  (1 leads)
- Sun 27 Dec | آراب فاينانس | موبكو تقفز بأرباحها إلى 12.139 مليار جنيه بنهاية سبتمبر 2026
  https://www.arabfinance.com/ar/news/newdetails/موبكو-تقفز-بأرباحها-إلى-12-مليار-جنيه-بنهاية-سبتمبر-2026
  (page: only 13 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## EAST  (3 leads)
- Tue 29 Dec | https://www.youlyou.com/ | الزمالك يستأنف تدريباته استعدادًا لمواجهة الشرقية للدخان في كأس مصر
  https://www.youlyou.com/132497
  > يعود فريق الزمالك إلى التدريبات الجماعية مساء اليوم الثلاثاء على الملعب الفرعي باستاد الدفاع الجوي؛ استعدادًا لمواجهة الشرقية للدخان في دور الـ16 من بطولة كأس مصر. وخسر فريق الزمالك بهدف دون رد على يد نظيره بيراميدز خلال المباراة التي جمعتهما ضمن منافسات الجولة 13 من الدوري.
- Sun 27 Dec | آراب فاينانس | الشرقية للدخان ترتفع بأرباحها قليلا بنهاية يونيو 2026
  https://www.arabfinance.com/ar/news/newdetails/الشرقية-للدخان-ترتفع-بأرباحها-قليلا-بنهاية-يونيو-الماضي
  (page: only 11 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Sun 27 Dec | جريدة الدستور | موقف الونش من مواجهة الزمالك والشرقية للدخان وإنبي في كأس مصر
  https://www.dostor.org/5827007
  (page: did not load (403))
## EFIH  (8 leads)
- Mon 28 Dec | AD HOC NEWS | e-finance stock: EGM call on December 27, 2026 sets January 20 vote
  https://www.ad-hoc-news.de/boerse/news/nebenwerte/e-finance-stock-egm-call-on-december-27-2026-sets-january-20-vote/70703603
  > The Egyptian Exchange reported on December 27, 2026 that e-finance For Digital and Financial Investments had invited stakeholders to an extraordinary general meeting scheduled for January 20, 2027. The Egyptian Exchange notice identifies the company by ISIN EGS743O1C013 and ticker EFIH.CA. The meeting is scheduled for January 20, 2027 at 3:00 p.m.
- Sun 27 Dec | مجلة البوصلة الاقتصادية | اليوم.. نهاية الحق في الحصول على التوزيع النقدي لـ "إي فاينانس"
  https://www.alboslanews.com/أسواق-مال/اليوم-نهاية-الحق-في-الحصول-على-التوزيع-النقدي-لـ-إي-فاينانس-433050
  > نهاية الحق في الحصول على التوزيع النقدي لـ "إي فاينانس" الأحد 27 ديسمبر 2026 -11:26 بنتهي مع ختام جلسة اليوم الأحد نهاية الحق في الحصول على توزيع الكوبون النقدي لشركة إي فاينانس للاستثمارات المالية والرقمية، بواقع 0.11 جنيه للسهم. [Figures on the page: standalone; consolidated; nine months. Check which one each figure is.]
- Sun 27 Dec | بوابة الأهرام | «إي فاينانس» في 2026.. قوة رقمية تدير معاملات تقترب من تريليوني جنيه وتفتح آفاقًا جديدة للاقتصاد المصري
  https://gate.ahram.org.eg/News/6040537.aspx
  (page: did not load (403))
## BQDC  (8 leads)
- Mon 28 Dec | بنكي | مقارنة بين حسابات التوفير بعائد يومي من بنك القاهرة أم أبوظبي الأول مصر؟
  https://www.bankygate.com/204639
  > تتنافس حسابات التوفير ذات العائد اليومي في تقديم عوائد تنافسية للعملاء الراغبين في استثمار مدخراتهم مع الاحتفاظ بمرونة السحب والإيداع والاستفادة من العائد بشكل يومي.
- Mon 28 Dec | الجريدة العقارية | بنك القاهرة.. ثقل مصرفي وآفاق استثمارية واعدة
  https://www.aleqaria.com.eg/post/details/363733/بنك-القاهرة-65784
  > يبدأ بنك القاهرة مرحلة جديدة من مسيرته، مدعومًا بأداء مالي قوي يعكس تطور أعماله المصرفية ونمو قاعدة موارده، بعدما سجل صافي أرباح مجمعة بلغ ١٣.١ مليار جنيه خلال أول تسعة أشهر من عام ٢٠٢٦، بمعدل نمو سنوي ٤.٧٪ مقارنة بالفترة المقابلة من العام السابق، فيما ارتفع صافي الربح المعدل بنسبة ١٩٪ بعد استبعاد الإيرادات الاستثنائية ... [Figures on the page: standalone; consolidated; unaudited or preliminary; nine months; first half. Check which one each figure is.]
- Mon 28 Dec | بوابة المصرف | بنك القاهرة يتيح 6 طرق لاستقبال حوالات المصريين بالخارج.. كيف تستلم أموالك حتى 200 ألف جنيه شهريًا؟
  https://www.almasraf.news/بنك-القاهرة-يتيح-6-طرق-لاستقبال-حوالات-ا/
  > يتيح بنك القاهرة ست قنوات لاستلام الحوالات المالية الواردة من الخارج، تشمل الحسابات المصرفية والبطاقات والمحافظ الإلكترونية ومنافذ الصرف النقدي. ويصل الحد الشهري المعلن للحوالات عبر المحافظ الإلكترونية إلى 200 ألف جنيه.
## EGAL  (1 leads)
- Mon 28 Dec | جريدة باور نيوز الاخبارية | جهاز تنظيم الكهرباء يوافق على إنشاء محطة شمسية بقدرة 500 ميجاوات ونظام تخزين بالبطاريات لتغذية مصنع مصر للألومنيوم
  https://powernews.cc/?p=297647
  (page: only 8 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## SKPC  (4 leads)
- Mon 28 Dec | اخبارك نت | «سيدي كرير للبتروكيماويات» تصرف 50 قرشًا للسهم كوبونًا نقديًا اعتبارًا من 31 ديسمبر | أموال الغد
  https://akhbarak.net/news/details/49633740/4/سيدي-كرير-للبتروكيماويات-تصرف-50-قرش-ا-للسهم-كوبون-ا-نقدي-ا-اعتبار-ا-من-31-ديسمبر-أموال-الغد
  > حددت شركة «سيدي كرير للبتروكيماويات – سيدبك» يوم 31 ديسمبر 2026 موعدًا لبدء صرف الكوبون النقدي رقم 22 للمساهمين، بقيمة صافية تبلغ 50 قرشًا للسهم، عن السنة المالية المنتهية في 31 ديسمبر 2025.
- Mon 28 Dec | Pioneers Misr | «سيدي كرير للبتروكيماويات» تحدد 31 ديسمبر لصرف كوبون نقدي بواقع 50 قرشاً للسهم
  https://pioneersmisr.com/126601/
  > حددت شركة «سيدي كرير للبتروكيماويات – سيدبك» يوم الخميس الموافق 31 ديسمبر 2026 موعداً لبدء صرف الكوبون النقدي رقم 22 للمساهمين، بقيمة صافية تبلغ 50 قرشاً للسهم الواحد، وذلك عن السنة المالية المنتهية في 31 ديسمبر 2025.
- Mon 28 Dec | جريدة البورصة | اليوم.. نهاية حق توزيع 0.5 جنيه لسهم "سيدي كرير"
  https://alborsaanews.com/2026/12/28/2016480
  > قررت شركة سيدي كرير للبتروكيماويات، أن ينتهي الحق في التوزيع النقدي 0.5 جنيه للسهم بإغلاق جلسة اليوم 28 ديسمبر. على أن يصرف التوزيع يوم 31 ديسمبر، وتتولى التنفيذ شركة مصر للمقاصة والإيداع والقيد المركزي. [Figures on the page: first half; one quarter. Check which one each figure is.]
## EFID  (8 leads)
- Mon 28 Dec | مانكيش نت | إيديتا تخفض رأس مالها إلى 416.7 مليون جنيه بإعدام 11 مليون سهم
  https://mangish.net/إيديتا-تخفض-رأس-مالها-إلى-416-7-مليون-جنيه-ب/
  > وافقت الجمعية العامة غير العادية لشركة إيديتا للصناعات الغذائية يوم الأحد الموافق 27 ديسمبر 2026، على تخفيض رأس المال المصدر والمدفوع للشركة، حيث تقرر إعدام 11.006 مليون سهم خزينة، بقيمة اسمية قدرها 20 قرشًا للسهم. وبناءً على ذلك، انخفض رأس المال من 418.9 مليون جنيه إلى 416.7 مليون جنيه.
- Mon 28 Dec | المصدر | عمومية «إيديتا» تقر تمويلًا بقيمة 25 مليون دولار من «IFC»
  https://www.almasdar.com/177498
  > عمومية «إيديتا» تقر تمويلًا بقيمة 25 مليون دولار من «IFC» وافقت الجمعية العامة غير العادية لشركة إيديتا للصناعات الغذائية، على إبرام عقد تمويل طويل الأجل بقيمة 25 مليون دولار مع مؤسسة التمويل الدولية (IFC)، لمدة 8 سنوات.
- Mon 28 Dec | بوابة الوفد الإلكترونية | ​تخفيض رأسمال شركة "إيديتا" عبر إعدام 11 مليون سهم خزينة
  https://www.alwafd.news/6035128
  (page: did not load (403))
- Mon 28 Dec | جريدة المطور | «إيديتا» تخفض رأس مالها 2.2 مليون جنيه.. كواليس إعدام أسهم خزينة اشترتها بـ192.6 مليون جنيه
  https://almotawwer.com/stock-exchange-and-stocks/339147/
  > بين تكلفة شراء بلغت 192.6 مليون جنيه وقيمة اسمية لا تتجاوز 2.2 مليون جنيه، وافقت الجمعية العامة غير العادية لشركة إيديتا للصناعات الغذائية على إعدام نحو 11 مليون سهم خزينة، في خطوة تستهدف تسوية أوضاع هذه الأسهم وإعادة تنظيم هيكل رأس المال، بالتزامن مع تحركات الشركة لتمويل توسعاتها الإقليمية.
- Mon 28 Dec | Pioneers Misr | «عمومية إيديتا» تصدق على تمويل بقيمة 25 مليون دولار مع «التمويل الدولية»
  https://pioneersmisr.com/126599/
- Mon 28 Dec | جريدة البورصة | عمومية “إيديتا” تُقر خفض رأسمالها إلى 416.7 مليون جنيه عبر إعدام أسهم خزينة
  https://alborsaanews.com/2026/12/28/2016496
- Mon 28 Dec | آراب فاينانس | Edita reduces issued capital to EGP 416.7M
  https://www.arabfinance.com/en/news/newdetails/edita-reduces-issued-capital-to-egp-416-million
- Mon 28 Dec | جريدة حابي | عمومية إيديتا توافق على تخفيض رأس المال المُصدر إلى 416.7 مليون جنيه
  https://hapijournal.com/2026/12/28/عمومية-إيديتا-توافق-على-تخفيض-رأس-الما/
## AAPL  (8 leads)
- Tue 29 Dec | InsuranceNewsNet | Apple Inc. $AAPL Stock Holdings Boosted by 49 Wealth Management LLC
  https://insurancenewsnet.com/oarticle/apple-inc-aapl-stock-holdings-boosted-by-49-wealth-management-llc
  (page: did not load (403))
- Mon 28 Dec | Yahoo Finance | Apple Stock (AAPL): A Premium Business Worth a Premium Price
  https://finance.yahoo.com/markets/stocks/articles/apple-stock-aapl-premium-business-204900254.html
  > If you asked me whether Apple (AAPL) is a premium business worth a premium price, I would say yes without hesitation. However, if you asked me whether I would buy the stock at its Christmas Eve closing price of $345.67, I might need a little more time to think about it.
- Mon 28 Dec | TradingView | What's Going On With Apple Stock Monday?
  https://www.tradingview.com/news/benzinga:b070e0930094b:0-what-s-going-on-with-apple-stock-monday/
  (page: only 55 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## MSFT  (8 leads)
- Tue 29 Dec | Blockchain News | Microsoft (MSFT) Stock Price Prediction: JPMorgan’s $625 target meets a low-volume rebound
  https://blockchain.news/news/20261229-price-prediction-target-msft-jpmorgans-625-meets-a-low-volume
  > Microsoft trades in a narrow recovery band Microsoft closed at $464.79 on December 28, 2026, with a modest 0.57% gain. The stock finished just above the pivot point at $464.70 and the 7-day simple moving average at $464.53, which keeps the short-term structure slightly constructive.
- Tue 29 Dec | TIKR.com | Opinion: A Capex Slowdown “Actually Ironically Benefits the Spenders.” Microsoft and Meta Holders Could Come Out Ahead
  https://www.tikr.com/blog/opinion-a-capex-slowdown-actually-ironically-benefits-the-spenders-microsoft-and-meta-holders-could-come-out-ahead?ref=yahoofinance&tlnk=yf-261229-6528qqmx
  > - Microsoft (MSFT) could benefit from slower AI spending as analysts project $33.7 billion in fiscal 2027 free cash flow, while Meta Platforms (META) faces negative free cash flow of $49.3 billion in 2027.
- Tue 29 Dec | TheStreet | Microsoft CEO pours cold water on Wall Street’s biggest bet
  https://www.thestreet.com/investing/stocks/microsoft-ceo-satya-nadella-cools-wall-street-ai-hype
  (page: did not load (403))
## NVDA  (8 leads)
- Tue 29 Dec | Seeking Alpha | Michael Burry says AI bubble is busted, questions Nvidia's reliance on Jensen Huang (NVDA)
  https://seekingalpha.com/news/4687083-michael-burry-says-ai-bubble-is-busted-questions-nvidias-reliance-on-jensen-huang
  (page: only 40 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Tue 29 Dec | The Globe and Mail | Elon Musk Just Gave Nvidia and SpaceX Investors Great News for 2027
  https://www.theglobeandmail.com/investing/markets/stocks/SPCX/pressreleases/9461282/elon-musk-just-gave-nvidia-and-spacex-investors-great-news-for-2027/
  (page: did not load (403))
- Tue 29 Dec | Invezz | Nvidia stock faces a New Year’s Day test after Trump’s latest China decision
  https://invezz.com/en-ae/news/2026/12/29/nvidia-stock-faces-a-new-years-day-test-after-trumps-latest-china-decision/
  > - Nvidia stock erased early losses to finish Monday at $141.85 per share. - New US chip export legislation is set to become law on January 1, 2027. - Nvidia’s latest outlook excludes revenue from China data centre compute.
## AMZN  (8 leads)
- Tue 29 Dec | blockchain.news | Amazon (AMZN) Stock Price Prediction: $274.34 Holds Above Key Averages as AWS AI Momentum Meets Stretched Near-Term Momentum
  https://blockchain.news/news/20261229-price-prediction-amzn-27434-holds-above-key-averages-as
  > What happened and why it matters Amazon’s latest company update, released on October 29, 2026, showed a stronger operating backdrop: third-quarter net sales rose 12% year over year to $201.9 billion, operating income reached $28.1 billion, and operating margin hit 13.9%, the highest in Amazon’s history.
- Tue 29 Dec | AD HOC NEWS | Amazon.com Inc. stock at EUR 256.90, up 0.41% before Xetra
  https://www.ad-hoc-news.de/boerse/news/vorboerse/amazon-com-inc-stock-at-eur-256-90-up-0-41-prozent-before-xetra/70708650
  > Amazon combines consumer retail, advertising, digital services and AWS cloud computing. On Xetra, the stock closed at EUR 255.85 on December 28, 2026. - Amazon combines consumer retail, advertising, digital services and cloud computing. - The S&P 500 provides the broader US equity-market backdrop.
- Tue 29 Dec | Borsatek | Amazon 80 milyar dolarlık kredi limitine erişecek
  https://www.borsatek.com/en/amazon-80-milyar-dolarlik-cip-kredisi/
  > Amazon, Cuba attack and chip restrictions on the agenda of the markets will be able to access a secured credit facility of up to $80 billion for hardware to be used in its infrastructure starting January 1, 2027. The company’s stock closed down 0.06 percent at $274.04 on Monday, December 28. [Figures on the page: nine months; one quarter. Check which one each figure is.]
## GOOGL  (8 leads)
- Tue 29 Dec | Blockchain News | Alphabet (GOOGL) Stock Price Prediction: $290.85 tests resistance as Citi and Ives lift targets to $375-$400
  https://blockchain.news/news/20261229-price-prediction-googl-29085-tests-resistance-as-citi-and
  > Price action is firm, but the tape is still working through resistance Alphabet (Google) (GOOGL) was last quoted at $290.85, up 1.01% on the session, with a 24-hour range of $287.41 to $291.64. That puts the stock almost exactly on its 7-day simple moving average of $290.78 and slightly above the pivot point at $289.97.
- Tue 29 Dec | AD HOC NEWS | Alphabet stock rises 0.84% to EUR 272.58 before Xetra
  https://www.ad-hoc-news.de/boerse/news/vorboerse/alphabet-stock-rises-0-84-prozent-to-eur-272-58-before-xetra/70708613
  > Alphabet operates Google services spanning search, advertising, cloud computing and artificial intelligence. On Xetra, the stock closed at EUR 270.30 on December 28, 2026. Google parent remains in focus
- Tue 29 Dec | The Economic Times | Alphabet Stock: Why Google parent shares are under pressure
  https://m.economictimes.com/markets/us-stocks/wall-street-guide/alphabet-stock-why-google-parent-shares-are-under-pressure/alphabet-stock-falls-amid-ai-spending-concerns/slideshow/137130345.cms
  > Shares of Alphabet come under pressure as investors reassess the outlook for artificial intelligence spending and its potential returns. Concerns over tighter US restrictions on AI chip exports also weigh on technology stocks. Alphabet underperforms the broader market, with the Nasdaq Composite and S&P 500 also ending lower.
## META  (8 leads)
- Tue 29 Dec | blockchain.news | Meta Platforms (META) Stock Price Prediction: $729.53 tests resistance as analysts split on AI cost pressure
  https://blockchain.news/news/20261229-price-prediction-meta-72953-tests-resistance-as-analysts-split
  > Price action is holding up, but resistance is close Meta Platforms (META) is trading at $729.53, up 0.33% over the past 24 hours, with the session range set between $722.78 and $733.70.
- Tue 29 Dec | BigGo Finance | "Middle East Buffett" Swaps Holdings in Year-End Spree: Kingdom Holding Cashes Out $2.07 Billion, With Alibaba, Tencent and Meta All on the List
  https://finance.biggo.com/news/ccdfbdbb-3ca4-47da-bdbb-555fd5b49738
  > "Middle East Buffett" Swaps Holdings in Year-End Spree: Kingdom Holding Cashes Out $2.07 Billion, With Alibaba, Tencent and Meta All on the List Saudi Arabian Prince Alwaleed bin Talal, known as the "Middle East Buffett," has launched a large-scale year-end portfolio adjustment through his investment flagship Kingdom Holding Co.
- Tue 29 Dec | TIKR.com | Opinion: A Capex Slowdown “Actually Ironically Benefits the Spenders.” Microsoft and Meta Holders Could Come Out Ahead
  https://www.tikr.com/blog/opinion-a-capex-slowdown-actually-ironically-benefits-the-spenders-microsoft-and-meta-holders-could-come-out-ahead?ref=yahoofinance&tlnk=yf-261229-6528qqmx
  > - Microsoft (MSFT) could benefit from slower AI spending as analysts project $33.7 billion in fiscal 2027 free cash flow, while Meta Platforms (META) faces negative free cash flow of $49.3 billion in 2027.
## TSLA  (8 leads)
- Tue 29 Dec | TipRanks | Judge Closes $40M Musk-Tesla SEC Settlement Fund
  https://www.tipranks.com/news/judge-closes-40m-musk-tesla-sec-settlement-fund
  (page: did not load (403))
- Tue 29 Dec | shattered.io | Analyst: Tesla-SpaceX Merger Makes Sense, Needs 2x Growth
  https://shattered.io/tesla-spacex-merger-makes-strategic-sense-needs-nearly-2x-growth-analyst-dec-29/
  > A Tesla-SpaceX merger still makes strategic sense, analysts say, even three weeks after the two companies walked away from the table on December 7. The sticking point is growth. That is the “nearly 2x” framing behind today’s headline, and we unpack what it does and does not prove below.
- Tue 29 Dec | Yahoo Finance | What Is Tesla (TSLA) Signaling With UK Energy Tariffs And Semi Deliveries?
  https://finance.yahoo.com/energy/articles/tesla-tsla-signaling-uk-energy-042207432.html
  > - Tesla (NasdaqGS:TSLA) plans to launch a UK household energy supply focused on EV and home battery owners, using tailored tariffs. - The firm aims to apply its virtual power plant model in the UK by linking residential customers with Tesla energy software and hardware.
## JPM  (8 leads)
- Tue 29 Dec | Blockchain News | Microsoft (MSFT) Stock Price Prediction: JPMorgan’s $625 target meets a low-volume rebound
  https://blockchain.news/news/20261229-price-prediction-target-msft-jpmorgans-625-meets-a-low-volume
  > Microsoft trades in a narrow recovery band Microsoft closed at $464.79 on December 28, 2026, with a modest 0.57% gain. The stock finished just above the pivot point at $464.70 and the 7-day simple moving average at $464.53, which keeps the short-term structure slightly constructive.
- Tue 29 Dec | Quantisnow | JPM: SEC Form FWP filed by JP Morgan Chase & Co.
  https://www.quantisnow.com/insight/sec-form-fwp-filed-by-jp-morgan-chase-co-6841256
  (page: did not load (403))
- Tue 29 Dec | Zee Business | Cyient DLM shares plunge 35% in two sessions; will the stock hit JPMorgan's Rs 530 target?
  https://www.zeebiz.com/market-news/news-cyient-dlm-shares-plunge-35-in-two-sessions-will-the-stock-hit-jpmorgans-rs-530-target-407781
  > Cyient DLM shares extended their losing streak for a second consecutive session on Tuesday, December 29, falling nearly 18 per cent amid concerns over the company's growth and profitability outlook after it cut its FY27 guidance. Cyient DLM share price [Figures on the page: consolidated; one quarter. Check which one each figure is.]
## XOM  (8 leads)
- Tue 29 Dec | Cyprus Business News | HELLENiQ ENERGY Holdings S.A. reaches an agreement with ExxonMobil to acquire its 70% participating interest in the 'Southwest Crete' offshore concession
  https://www.cbn.com.cy/article/137813/helleniq-energy-holdings-s-a-reaches-an-agreement-with-exxonmobil-to-acquire-its-70-participating-interest-in-the-southwest-crete-offshore-concession
  > HELLENiQ ENERGY Holdings S.A. has reached an agreement with ExxonMobil to acquire its 70% participating interest in the 'Southwest Crete' offshore concession, increasing its stake to 100%.
- Tue 29 Dec | JPT Homepage | Chevron, ExxonMobil Advance Iraq Oilfield Projects To Boost Output
  https://jpt.spe.org/chevron-exxonmobil-advance-iraq-oilfield-projects-to-boost-output
  > ExxonMobil and Chevron have signed preliminary term sheets with Iraqi state-owned companies to advance projects to boost production at southern Iraq’s West Qurna 2, Majnoon, and Nasiriyah oil fields as the country seeks to double its current oil production to 8–10 million B/D within the next 6 years to expand its exports.
- Tue 29 Dec | eKathimerini.com | Why ExxonMobil left Crete
  https://www.ekathimerini.com/economy/energy/1325711/why-exxonmobil-left-crete/
  > Helleniq Energy announced an agreement on December 24 to acquire ExxonMobil’s 70% stake in a venture for the “Southwest of Crete” concession, acquiring all rights to the concession. The decision had been made at least six months earlier.
## AVGO  (8 leads)
- Tue 29 Dec | blockchain.news | Broadcom (AVGO) Stock Price Prediction: $406.50 after a 97% revenue surge, but momentum is stretched near $411.77 resistance
  https://blockchain.news/news/20261229-price-prediction-avgo-40650-after-a-97-revenue-surge
  > What moved AVGO shares Broadcom (AVGO) jumped after the company reported fourth-quarter fiscal 2026 revenue of $35.4 billion, up 97% from the prior year period, alongside GAAP diluted EPS of $3.22 and non-GAAP diluted EPS of $3.91.
- Tue 29 Dec | AD HOC NEWS | Broadcom stock gains 2.32% to EUR 380.63 before Xetra
  https://www.ad-hoc-news.de/boerse/news/vorboerse/broadcom-stock-gains-2-32-prozent-to-eur-380-63-before-xetra/70708635
  > Broadcom develops advanced semiconductor solutions and infrastructure software for technology markets. On Xetra, the stock closed at EUR 372.00 on December 28, 2026. Broadcom stock trades higher - Broadcom develops advanced semiconductor solutions and critical infrastructure software. Its investor materials are available through the Broadcom Investor Center.
- Tue 29 Dec | Univest | US AI Stocks: Nvidia, Broadcom, AMD and Micron on 28 Dec
  https://univest.in/blogs/us-ai-stocks-28-december-2026-nvidia-flat-broadcom-gains-micron-slips-cuba-strike-china-chip-curbs-nifty-it-impact
  > US AI Stocks on 28 December 2026: Nvidia Ends Flat, Broadcom Gains 1.4% and Micron Slips 1.8% as the Cuba Strike and China Chip Curbs Weigh on the Nasdaq Updated: 29 Dec 2026 • 10:01 am
## BRK.B  (8 leads)
- Tue 29 Dec | TradingView | Key facts: Berkshire raised Delta stake; operating earnings fell; stock buys topped sales
  https://www.tradingview.com/news/tradingview:860dc5f4fee6e:0-key-facts-berkshire-raised-delta-stake-operating-earnings-fell-stock-buys-topped-sales/
  > Key facts: Berkshire raised Delta stake; operating earnings fell; stock buys topped sales Less than 1 min read - Bought a 9.8% stake in Delta Air Lines for nearly $5.4 billion and increased it to 10.6% by mid-December. - Reported nearly $46 billion in 2025 operating cash flow; operating earnings fell 6% to $44.5 billion.
- Tue 29 Dec | 머니투데이 | Buffett Donates Stocks Until the End… In Korea, the "5% Rule" Triggers a Tax Bomb
  https://www.mt.co.kr/en/stock/2026/12/29/2026122914511014738
  > The so-called "5 percent rule," which imposes gift tax of up to 50 percent on shares exceeding the 5 percent threshold when public-interest foundations affiliated with large business groups receive donations of voting shares, is discouraging business leaders from donating stocks. The regulation was tightened 32 years ago to prevent improper inheritance and gifting.
- Tue 29 Dec | cwibc.co.id | Becky Quick Rejects Access to Buffett Family Trust
  https://cwibc.co.id/en/becky-quick-buffett-family-trust
  > Becky Quick Rejects Access to Buffett Family Trust A longstanding friendship with Warren Buffett placed CNBC anchor Becky Quick among 28 people eligible for financial assistance through a trust established in his will. However, Quick declined the opportunity to receive money, explaining her decision during a television appearance on December 15.
## WMT  (8 leads)
- Tue 29 Dec | Simply Wall St | Will Digital Profit Gains Change Walmart (WMT) Stock Narrative
  https://simplywall.st/stocks/us/consumer-retailing/nasdaq-wmt/walmart/news/will-digital-profit-gains-change-walmart-wmt-stock-narrative
  > - Walmart’s latest update highlights stronger digital economics, with U.S. e-commerce margins above 12%, supported by advertising, Walmart+ membership fees, and more efficient fulfillment. - This shift toward higher-margin online revenue streams and membership spending changes how Walmart balances heavy investment in delivery with profit quality over time.
- Tue 29 Dec | GuruFocus | Walmart (WMT) Falls 0.3%, GF Score 85/100
  https://www.gurufocus.com/news/9273661/walmart-wmt-falls-03-gf-score-85100
  (page: did not load (403))
- Mon 28 Dec | DeSoto County News | Suspect in Custody After Shooting at Southaven Walmart on Southcrest Parkway
  https://desotocountynews.com/mississippi-news/suspect-in-custody-after-shooting-at-southaven-walmart-on-southcrest-parkway/
  > — A suspect is in custody and one person was injured in a shooting Monday afternoon at the Walmart on Southcrest Parkway in Southaven, according to the Southaven Police Department.
## V  (8 leads)
- Tue 29 Dec | GuruFocus | Visa (V) Down 0.1% but Still Overvalued
  https://www.gurufocus.com/news/9273663/visa-v-down-01-but-still-overvalued
  (page: did not load (403))
- Mon 28 Dec | Barron's | Why Visa Stock Is Pacing Its Best Year Since 2019
  https://www.barrons.com/articles/visa-stock-best-year-since-2019-f66ed5f7
  (page: did not load (401))
- Mon 28 Dec | Zacks Investment Research | Top Analyst Reports for Apple, Visa & Cisco
  https://www.zacks.com/research-daily/3051079/top-analyst-reports-for-apple-visa-cisco
  > Monday, December 28, 2026 The Zacks Research Daily presents the best research output of our analyst team. Today's Research Daily features new research reports on 16 major stocks, including Apple Inc. These research reports have been hand-picked from the roughly 70 reports published by our analyst team today. Attacks Cuba, Trade Deficit Reaches Record -$162.7B
## ORCL  (8 leads)
- Tue 29 Dec | blockchain.news | Oracle (ORCL) Stock Price Prediction: Earnings beat holds the floor above $116.55 as bulls test $120.56 resistance
  https://blockchain.news/news/20261229-price-prediction-orcl-earnings-beat-holds-the-floor-above
  > Oracle’s post-earnings setup is constructive, but not yet confirmed Oracle’s latest quarterly results gave the stock a fundamental lift. CNBC reported on December 15, 2026 that adjusted earnings came in at $2.04 per share versus an LSEG consensus estimate of $1.89, while revenue reached $22.1 billion against $21.32 billion expected.
- Tue 29 Dec | AD HOC NEWS | Oracle Corporation stock: EUR 110.90, up 1.86% before Xetra
  https://www.ad-hoc-news.de/boerse/news/vorboerse/oracle-corporation-stock-eur-110-90-up-1-86-prozent-before-xetra/70708654
  > Oracle provides cloud infrastructure, database technology and enterprise applications to businesses worldwide. On Xetra, the stock closed at EUR 108.88 on December 28, 2026. - The US market backdrop is represented by the S&P 500.
- Tue 29 Dec | Gotrade | Why Is Oracle Stock Down? ORCL Falls 1.9% to $117.71 (Dec 28)
  https://www.heygotrade.com/en/news/oracle-orcl-stock-news-december-29-2026/
  > AI-powered contentSome parts of this article are powered by AI. - Oracle (ORCL) fell 1.94% to $117.71 on December 28, 2026, a larger drop than the ETFs tracking the main US indexes. - By outside estimates, OpenAI makes up about half of Oracle's $638 billion contract backlog.
## COST  (8 leads)
- Tue 29 Dec | OKX | Costco Wholesale Corporation (xCOST) Stock Price Today | Live Chart & Quote
  https://www.okx.com/stock/costco-wholesale-corporation-xcost
  > Costco Wholesale Corporation, alongside its group entities, operates membership-based retail warehouses across a broad international scope, spanning the United States, Puerto Rico, Canada, the United Kingdom, Mexico, Japan, South Korea, Australia, Spain, France, Iceland, China, and Taiwan. These outlets provide customers with an extensive array of both well-known branded and proprietary private-label products. [Figures on the page: unaudited or preliminary; one quarter. Check which one each figure is.]
- Tue 29 Dec | GuruFocus | Costco Wholesale (COST) Jumps 0.1%, GF Score 93/100
  https://www.gurufocus.com/news/9273673/costco-wholesale-cost-jumps-01-gf-score-93100
  (page: did not load (403))
- Mon 28 Dec | Yahoo Finance | Costco shoppers have just days left to claim cash back reward
  https://finance.yahoo.com/small-business/articles/costco-shoppers-just-days-left-223332091.html
  > Some Costco shoppers only have a few days left to claim rewards offered by their credit cards. Warehouse club members who carry the store's co-branded Citi credit card can cash in their rewards up until they expire at the end of the year.
## NFLX  (8 leads)
- Tue 29 Dec | Seeking Alpha | Netflix: It Makes Sense To Stay Bearish
  https://seekingalpha.com/article/4980696-netflix-it-makes-sense-to-stay-bearish
  (page: did not load (403))
- Mon 28 Dec | MarketBeat | Netflix (NASDAQ:NFLX) Stock Falls 1.5% - What's Next?
  https://www.marketbeat.com/instant-alerts/price-netflix-nasdaq-nflx-stock-falls-15-whats-next-2026-12-28/
  (page: did not load (403))
- Mon 28 Dec | Benzinga | Michael Burry Warns Netflix Could Be Headed for a ‘Big Dumb Deal’
  https://www.benzinga.com/trading-ideas/long-ideas/26/12/64468892/michael-burry-warns-netflix-could-be-headed-for-a-big-dumb-deal
  (page: did not load (403))
## INTC  (8 leads)
- Tue 29 Dec | Moomoo | Options Scan | Intel Volume Rises 55.3% as Anthropic Activity Halves
  https://www.moomoo.com/community/feed/options-scan-intel-volume-rises-55-3-as-anthropic-activity-117868315410438
  > 2026 Market Recap: The Stories That Shaped Stock Markets Publication date: December 29, 2026 (Beijing) | U.S. session reviewed: December 28, 2026 The$Dow Jones Industrial Average (.DJI.US)$closed at 50,481.92, down 0.11%. The$Nasdaq Composite Index (.IXIC.US)$finished at 25,090.63, down 0.38%, and the$S&P 500 Index (.SPX.US)$ended at 7,418.97, down 0.16%. These are regular-session closes at 4 p.m.
- Tue 29 Dec | Kotak Neo | AI Stocks Recover From Early Selling Pressure: How Nvidia, Broadcom, AMD and Intel Stocks Progressed on Wall Street
  https://www.kotakneo.com/news/global-markets/ai-stocks-recover-from-early-selling-pressure-how-nvidia-broadcom-amd-and-intel-stocks-progressed-on-wall-street/
  > AI Stocks Recover From Early Selling Pressure: How Nvidia, Broadcom, AMD and Intel Stocks Progressed on Wall Street AI stocks had a volatile Monday session on Wall Street. Nvidia, Broadcom, AMD, Intel and Marvell Technology were initially under pressure as worries over US-China semiconductor limits and geopolitical...
- Tue 29 Dec | GuruFocus | Intel (INTC) Jumps 2.4%, GF Score 71/100
  https://www.gurufocus.com/news/9273684/intel-intc-jumps-24-gf-score-71100
  (page: did not load (403))
- Tue 29 Dec | Pluang | Intel investors filed a class action alleging t...
  https://pluang.com/en/news-feed/gugatan-class-action-investor-intel-atas-klaim-permintaan-dan-pertumbuhan
  (page: did not load (403))
- Mon 28 Dec | MarketBeat | Intel (NASDAQ:INTC) Shares Up 2.4% - Time to Buy?
  https://www.marketbeat.com/instant-alerts/price-intel-nasdaq-intc-shares-up-24-time-to-buy-2026-12-28/
- Mon 28 Dec | TipRanks | Intel Stock (NASDAQ:INTC) Gains amid New Chip Export Law
  https://www.tipranks.com/news/intel-stock-nasdaqintc-gains-amid-new-chip-export-law
- Mon 28 Dec | RealMoney Pro | Chart of the Day: Intel’s Chart Tells Us Something Different Than Earnings
  https://pro.thestreet.com/portfolio/chart-of-the-day-intels-chart-tells-us-something-different-than-earnings
- Mon 28 Dec | 재경일보 | Intel Shares Edge Lower Amid Policy Changes Regarding AI Chip Exports
  https://news.jkn.co.kr/editions/english/post/1205077
## LLY  (8 leads)
- Tue 29 Dec | TradingView | Key facts: Eli Lilly tirzepatide earns $16.1 billion; targets rise; two drug prices cut
  https://www.tradingview.com/news/tradingview:09ef9b746d556:0-key-facts-eli-lilly-tirzepatide-earns-16-1-billion-targets-rise-two-drug-prices-cut/
  > Key facts: Eli Lilly tirzepatide earns $16.1 billion; targets rise; two drug prices cut Less than 1 min read - Tirzepatide, sold as Mounjaro and Zepbound, generated $16.1 billion in third-quarter revenue, 66% of total revenue. - Morgan Stanley raised its target to $1,795; HSBC raised its target to $1,100 and rates LLY Reduce.
- Tue 29 Dec | Yahoo Finance | Eli Lilly (LLY) Stock May Be 23% Undervalued After Raised 2026 Guidance
  https://finance.yahoo.com/markets/stocks/articles/eli-lilly-lly-stock-may-060438384.html
  > Eli Lilly has turned a long run in obesity and diabetes treatments into a market value of over US$1t, which makes its current share price largely a question about the durability and size of its future cash flows.
- Tue 29 Dec | GuruFocus | Eli Lilly and (LLY) Falls 0.3%, GF Score 93/100
  https://www.gurufocus.com/news/9273652/eli-lilly-and-lly-falls-03-gf-score-93100
  (page: did not load (403))
Read 84 lead pages for you (logged in the research log); open a page only where the excerpt is not enough.
- No leads: PHDC, ORAS, EMFD, AMOC.
