# Desk brief, Wednesday, December 23, 2026

Built by run_data.py. Work for the run, not for publication.

## Steps
- **intraday**: FAILED in 420s (GitHub Actions). STOPPED after 420s
    STOPPED after 420s
- **rates**: ok in 1s (GitHub Actions). Rates: VIX to 2026-12-22 (17.35); Treasury yields to 2026-12-22 (10-year 5.02%).
- **valuation**: FAILED in 240s (GitHub Actions). STOPPED after 240s
    STOPPED after 240s
- **movers**: ok in 134s (GitHub Actions). Market values: 21 of 39 updated
- **calendar**: ok in 0s (GitHub Actions). 2027-03-04 ETEL results  2026-12-31
- **indicators**: ok in 0s (GitHub Actions). indicators: 49 series; EGX30 down, RSI 49.6
- **fairvalue**: ok in 1s (GitHub Actions). fair value: 54 stocks, k 17.0%, median P/E 9.3; cheapest ENGC +112%, AMOC +97%, MASR +87%; dearest VALU -53%, BTFH -61%, ARAB -76%
- **views**: ok in 0s (GitHub Actions). Views: nothing to change.
- **results**: ok in 52s (GitHub Actions). 
- **news**: ok in 170s (GitHub Actions). 
- **leads**: ok in 194s (GitHub Actions). 
- **sources**: english.mubasher.info: 4 failed, 0 needed a retry (fetch_movers.py); query2.finance.yahoo.com: 2 failed, 0 needed a retry (fetch_intraday.py); api.nasdaq.com: 29 failed, 0 needed a retry (fetch_intraday.py, fetch_valuation.py, fetch_movers.py); data.sec.gov: 7 failed, 0 needed a retry (results_due.py); news.google.com: 0 failed, 25 needed a retry.

## Since the last desk (2026-12-22, closes as of 2026-12-21)
- EGX sessions to cover: 2026-12-22. Flows still missing for: 2026-12-22 (add each to desk/flows.json, with its links).
- News leads reach back 2 days. Write the sections, stories and stock news across every session since the last desk, not only the latest one; the movers of the sessions in between are under "missed" below.

## What moved (latest close against the one before)
- EGX30 50,609.30 (+0.39%); EGX70 EWI 16,503.00 (+1.23%); USD/EGP 53.89 (-0.21%); Gold 21K 5,635.00 (-1.74%); Brent 93.90 (+3.63%); S&P 500 7,318.07 (-0.42%); Nasdaq 24,745.98 (-1.08%); Bitcoin 47,307.00 (+5.13%)
- Desk stocks that moved 3% or more (each needs its leads opened and a stock line in the research log): AMOC +5.1%, NVDA -4.6%, CLHO +3.4%, INTC -3.3%, EGAL +3.1%.
- Trend and momentum worth a mention (description only, never a reason on its own):
    - JUFO: In a downtrend: below its 50-day average, which is below the 200-day; RSI 28, washed out: below 30.
    - MFPC: In a downtrend: below its 50-day average, which is below the 200-day; RSI 37, neither stretched nor washed out; the 50-day average crossed below the 200-day today; momentum turned down 2 sessions ago (MACD crossed its signal line).
    - B: In an uptrend: above its 50-day average, which is above the 200-day; RSI 62, neither stretched nor washed out; momentum turned up today (MACD crossed its signal line).
    - JPM: In a downtrend: below its 50-day average, which is below the 200-day; RSI 44, neither stretched nor washed out; the 50-day average crossed below the 200-day today; momentum turned up today (MACD crossed its signal line).
    - XOM: No clear trend: 4.8% below its 50-day average and 0.7% above the 200-day; RSI 49, neither stretched nor washed out; momentum turned up today (MACD crossed its signal line).

## Movers that still need a reason (top five each way, 5% or more)
- EGX COSG (Cairo Oils & Soap) +14.8%; EGX TANM (Tanmiya for Real Estate Investment) +7.2%; EGX SUGR (Delta Sugar) +6.8%; EGX KABO (El Nasr Clothing & Textiles) +5.8%; EGX EGTS (Egyptian for Tourism Resorts) +5.4%; EGX CRST (Creast mark For Contracting) -7.9%; US STRD (Strategy Inc 10 % Perp Stride Pfd Registered Shs Series A) +8.2%; US STRK (Strategy Inc 8 % Pfd Registered shs Series A) +6.4%; US MSTR (Strategy) +6.1%; US CDNS (Cadence Design Systems) -13.9%; US COHR (Coherent) -12.6%; US SNPS (Synopsys) -10.7%; US IONQ (IonQ) -9.7%; US CBRS (Cerebras Systems) -9.5%

Leads for them (open before using; never guess a reason):
```
EGX: Mubasher's list failed (HTTP Error 401: Unauthorized); reading the session from TradingView
EGX: 2026-12-22 (TradingView's previous closes, read during the next session; Mubasher's list refused), 184 stocks
EGX week and month: EGX stocks trading at least EGP 1m a day on average (199)
US: 2026-12-22, 844 companies
US week and month: US companies worth $10bn or more (843)
EGX30 heatmap: 2026-12-22, 31 members
US heatmap: 2026-12-22, 100 members
Market values: 21 of 39 updated

# EGX 2026-12-22
## COSG +14.8%  Cairo Oils & Soap
- Tue 22 Dec | TradingView | Cairo Oils & Soap Market Cap – EGX:COSG
  https://www.tradingview.com/symbols/EGX-COSG/financials-market-cap/
  > Current and historical market cap As of Dec 23, 2026, Cairo Oils & Soap market cap is 842.40 M EGP. It moves with the COSG stock price and the number of shares outstanding — track both below alongside yearly changes to see what drives Cairo Oils & Soap valuation.
## TANM +7.2%  Tanmiya for Real Estate Investment
- no headlines found
## SUGR +6.8%  Delta Sugar
- no headlines found
## KABO +5.8%  El Nasr Clothing & Textiles
- no headlines found
## EGTS +5.4%  Egyptian for Tourism Resorts
- no headlines found
## CRST -7.9%  Creast mark For Contracting
- no headlines found
## RUBX -2.9%  Rubex International for Plastic & Acrylic Manufacturing
- Tue 22 Dec | TradingView | Rubex International for Plastic & Acrylic Manufacturing Market Cap – EGX:RUBX
  https://www.tradingview.com/symbols/EGX-RUBX/financials-market-cap/
## NIPH -2.5%  El-Nile Co. for Pharmaceuticals & Chemical Industries
- no headlines found
## FNAR -2.4%  Al Fanar Contracting Construction Trade Import & Export
- no headlines found
## CIRA -2.3%  Cairo For Investment And Real Estate Developments -CIRA Education
- no headlines found

# US 2026-12-22
## STRD +8.2%  Strategy Inc 10 % Perp Stride Pfd Registered Shs Series A
- no headlines found
## STRK +6.4%  Strategy Inc 8 % Pfd Registered shs Series A
- Tue 22 Dec | TradingView | Strategy Inc 8 % Pfd Registered shs Series A Market Cap – DUS:MIG
  https://www.tradingview.com/symbols/DUS-MIG/financials-market-cap/
  (page: only 62 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## MSTR +6.1%  Strategy
- Wed 23 Dec | TechGraph | Strategy Inc (MSTR) Share Price Today, Live Chart and News
  https://techgraph.co/stock-market/quote/mstr/
  > Buy or sell Strategy With our partner brokers The company MicroStrategy Inc was founded in 1989 and is headquartered in Tysons Corner, Virginia. MicroStrategy also specializes in providing mobile solutions that allow businesses to access important business data from anywhere and at any time.
- Wed 23 Dec | Cryptonews.net | Strategy, MP Materials, Coherent, Coinbase and Bitmine: Why These 5 Stocks Are on Investors' Radar Today
  https://cryptonews.net/news/finance/33937670/
  > Strategy gained 6.09% to close at $61.51 after trading between $57.11 and $61.76. Its 52-week range is $51.65 to $197.00. Shares rose 1.92% to $62.69 in after-hours trading. Strategy disclosed Monday that it , bringing its holdings to 855,000 as of Dec.
- Wed 23 Dec | Benzinga | Strategy and Crypto-Linked Stocks Rise Overnight
  https://www.benzinga.com/markets/equities/26/12/64396064/strategy-crypto-linked-stocks-edge-higher-overnight-bitcoin-rebound
  (page: did not load (403))
- Wed 23 Dec | TradingView | Strategy, Coinbase Stocks Rise Overnight as Anthropic’s Claude Puts Bitcoin’s Quantum Defense Under the Microscope
  https://www.tradingview.com/news/benzinga:b5b657dfe094b:0-strategy-coinbase-stocks-rise-overnight-as-anthropic-s-claude-puts-bitcoin-s-quantum-defense-under-the-microscope/
  (page: only 62 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## EXE +5.0%  Expand Energy
- Tue 22 Dec | The Globe and Mail | Citi Reaffirms Their Buy Rating on Expand Energy (EXE)
  https://www.theglobeandmail.com/investing/markets/stocks/EXE-Q/pressreleases/9392548/citi-reaffirms-their-buy-rating-on-expand-energy-exe/
- Tue 22 Dec | GuruFocus | Expand Energy (EXE) Stock: A Hidden Value Trap? Unpacking the Risks and Rewards
  https://www.gurufocus.com/news/9268214/expand-energy-exe-stock-a-hidden-value-trap-unpacking-the-risks-and-rewards
- Tue 22 Dec | GuruFocus | Expand Energy (EXE) Up 5.0%: GF Value $137.79 vs $85.89
  https://www.gurufocus.com/news/9268249/expand-energy-exe-up-50-gf-value-13779-vs-8589
- Tue 22 Dec | Quiver Quantitative | Expand Energy gains as natural gas strength appears to lift producers
  https://www.quiverquant.com/news/Expand+Energy+gains+as+natural+gas+strength+appears+to+lift+producers
## RRC +4.6%  Range Resources
- Wed 23 Dec | Seeking Alpha | EQT: There Are Better Options After The Merger With Range Resources (Rating Downgrade)
  https://seekingalpha.com/article/4979824-eqt-there-are-better-options-after-the-merger-with-range-resources-downgrade
- Tue 22 Dec | GuruFocus | Range Resources (RRC)'s True Worth: A Complete Analysis of Its Market Value
  https://www.gurufocus.com/news/9268270/range-resources-rrcs-true-worth-a-complete-analysis-of-its-market-value
- Tue 22 Dec | GuruFocus | Range Resources (RRC) Up 4.6% and Still Undervalued
  https://www.gurufocus.com/news/9268296/range-resources-rrc-up-46-and-still-undervalued
- Tue 22 Dec | StockTitan | Range Resources SVP & General Counsel Gets Restricted Stock
  https://www.stocktitan.net/sec-filings/RRC/form-4-range-resources-corp-insider-trading-activity-fc64018ec102.html
## CDNS -13.9%  Cadence Design Systems
- Wed 23 Dec | Simply Wall St | Why Cadence Design Systems Stock Is Moving on Chip Export Curbs
  https://simplywall.st/stocks/us/software/nasdaq-cdns/cadence-design-systems/news/why-cadence-design-systems-stock-is-moving-on-chip-export-cu
  > - Cadence Design Systems has been swept up in sector pressure after U.S. lawmakers advanced tighter chip export controls to China, a move that has weighed on sentiment across AI and semiconductor suppliers.
- Wed 23 Dec | Stocktwits | Synopsys, Cadence Design Stocks Plunge: Anthropic’s New Claude Model’s 3D Modeling And Simulation Gains Add To Pressure
  https://stocktwits.com/news-articles/markets/equity/synopsys-cadence-design-stocks-plunge-anthropic-s-new-claude-model-s-3-d-modeling-and-simulation-gains-add-to-pressure/cNdKJCFRaIF
  > Anthropic's (ANT) launch of Claude Opus 5.6 and Sonnet 5.6 has added to investor concerns about competition from AI in the chip-design software market, sending shares of Synopsys (SNPS) and Cadence Design Systems (CDNS) lower this week.
- Tue 22 Dec | GuruFocus | Cadence Design Systems (CDNS)'s True Worth: A Complete Analysis of Its Market Value
  https://www.gurufocus.com/news/9268227/cadence-design-systems-cdnss-true-worth-a-complete-analysis-of-its-market-value
  (page: did not load (403))
- Tue 22 Dec | GuruFocus | Cadence Design Systems (CDNS) Falls 13.9%, GF Score 98/100
  https://www.gurufocus.com/news/9268183/cadence-design-systems-cdns-falls-139-gf-score-98100
  (page: did not load (403))
## COHR -12.6%  Coherent
- Wed 23 Dec | BigGo Finance | Coherent Sheds 12.6% as Congress Sends Chip-Export Bill to Trump; Analysts Still See 40% Upside
  https://finance.biggo.com/news/ab51374d-896a-4576-a488-2ae5e684364c
  > Coherent Sheds 12.6% as Congress Sends Chip-Export Bill to Trump; Analysts Still See 40% Upside (COHR) tumbled 12.6% on Tuesday, closing at $248.63, as a selloff in semiconductor shares spread to the optical-networking names that supply AI data centers.
- Wed 23 Dec | TipRanks | Coherent Stock Drops on U.S. Chip Restrictions – Analysts See 40.6% Upside
  https://www.tipranks.com/news/coherent-stock-drops-on-u-s-chip-restrictions-analysts-see-40-6-upside
  (page: did not load (403))
- Wed 23 Dec | Cryptonews.net | Strategy, MP Materials, Coherent, Coinbase and Bitmine: Why These 5 Stocks Are on Investors' Radar Today
  https://cryptonews.net/news/finance/33937670/
  > Strategy gained 6.09% to close at $61.51 after trading between $57.11 and $61.76. Its 52-week range is $51.65 to $197.00. Shares rose 1.92% to $62.69 in after-hours trading. Strategy disclosed Monday that it , bringing its holdings to 855,000 as of Dec.
- Wed 23 Dec | Yahoo Finance | Coherent Stock Is Down 12.6% Has The Bull Case Changed?
  https://finance.yahoo.com/markets/stocks/articles/coherent-stock-down-12-6-001337209.html
  > - Coherent reported first quarter fiscal 2027 revenue of US$2,370.3m, with Datacenter & Communications contributing 82% of sales and strong demand from AI infrastructure customers supporting the optical networking business. - Despite sector pressure from new U.S.
## SNPS -10.7%  Synopsys
- Wed 23 Dec | AD HOC NEWS | Synopsys stock EUR 397.00, down 0.38% before Xetra
  https://www.ad-hoc-news.de/boerse/news/vorboerse/synopsys-stock-eur-397-00-down-0-38-prozent-before-xetra/70696767
  > Synopsys provides electronic design automation solutions, systems verification and semiconductor intellectual property for chip and system makers. On Xetra, the stock closed at EUR 398.50 on Tuesday, December 22, 2026. Synopsys business and products - Synopsys provides electronic design automation solutions and semiconductor intellectual property for chip and system development.
- Wed 23 Dec | Startup Fortune | Synopsys falls 10.7% as Cadence drops 13.9% on a chip export bill and AI fears
  https://startupfortune.com/synopsys-falls-107-as-cadence-drops-139-on-a-chip-export-bill-and-ai-fears/
  > Chip design software makers took the worst of Tuesday's chip selloff, and Synopsys is the one that signed up OpenAI as a partner. If you own either stock, the fall tells you more about what investors fear than about what changed in the business.
- Wed 23 Dec | Stocktwits | Synopsys, Cadence Design Stocks Plunge: Anthropic’s New Claude Model’s 3D Modeling And Simulation Gains Add To Pressure
  https://stocktwits.com/news-articles/markets/equity/synopsys-cadence-design-stocks-plunge-anthropic-s-new-claude-model-s-3-d-modeling-and-simulation-gains-add-to-pressure/cNdKJCFRaIF
  > Anthropic's (ANT) launch of Claude Opus 5.6 and Sonnet 5.6 has added to investor concerns about competition from AI in the chip-design software market, sending shares of Synopsys (SNPS) and Cadence Design Systems (CDNS) lower this week.
- Wed 23 Dec | Yahoo Finance | Synopsys (SNPS) Could Be a Big AI Winner in 2027 as Michael Burry Bets on Nvidia’s Rebound
  https://finance.yahoo.com/technology/ai/articles/synopsys-snps-could-big-ai-004338577.html
  > We just published our list of the 10 Best AI Stocks to Buy for 2027 as Michael Burry Bets on an Nvidia Rebound, and Synopsys, Inc. (NASDAQ:SNPS) ranked 8th on this list.
## IONQ -9.7%  IonQ
- Wed 23 Dec | AD HOC NEWS | IonQ Loses Ground as Washington Tightens Chip Rules and BofA Trims Its Target
  https://www.ad-hoc-news.de/boerse/news/unternehmensnachrichten/ionq-loses-ground-as-washington-tightens-chip-rules-and-bofa-trims-its-target/70696812
  > IonQ shares came under pressure Tuesday, sliding 9.8% on Tradegate as part of a broader retreat across quantum computing and technology names. The selloff coincided with US legislation tightening export controls on AI chips, a development that weighed on the sector as a whole.
- Wed 23 Dec | AD HOC NEWS | IonQ Slips in Tech-Wide Retreat as Overseas Partnerships and SEC Filing Draw Scrutiny
  https://www.ad-hoc-news.de/boerse/news/unternehmensnachrichten/ionq-slips-in-tech-wide-retreat-as-overseas-partnerships-and-sec-filing-draw-scrutiny/70696390
  > IonQ shares fell 9.8% on Tuesday on Tradegate, caught in a broad selloff across technology stocks after the U.S. Congress passed legislation tightening export controls on advanced chips to China. The stock's slide came as IonQ filed a prospectus supplement with the U.S.
- Wed 23 Dec | Yahoo Finance | IonQ (IONQ) Stock Looks Rich Against Its Earnings Outlook
  https://finance.yahoo.com/markets/stocks/articles/ionq-ionq-stock-looks-rich-050958524.html
  > IonQ has been on a volatile ride, with big swings in the share price now forcing a closer look at what investors are actually paying for its earnings.
- Wed 23 Dec | Coinbase | IonQ, Inc. Price (IONQc)
  https://www.coinbase.com/en-it/price/ionq-inc-base-0xb20000000000000000000058f143099d5f79b0ec
  > (Coinbase Tokenized Stock) (IONQc) (Coinbase Tokenized Stock) is an onchain certificate that provides economic exposure to shares of IonQ, Inc. Each token initially represents a 1:1 beneficial interest in shares held in a segregated custody account with a regulated broker-dealer and custodian. What Is IonQ, Inc.
## CBRS -9.5%  Cerebras Systems
- Tue 22 Dec | MarketBeat | Cerebras Systems (NASDAQ:CBRS) Stock Price Down 9.5% - Here's What Happened
  https://www.marketbeat.com/instant-alerts/price-cerebras-systems-nasdaq-cbrs-stock-price-down-95-heres-what-happened-2026-12-22/
  > Cerebras Systems (NASDAQ:CBRS) Stock Price Down 9.5% - Here's What Happened - Cerebras shares fell 9.5% in Tuesday midday trading, dropping from a prior close of $141.38 to $127.89 on roughly average volume.
- Tue 22 Dec | TradingView | Nvidia Rival Cerebras Faces a $26 Billion Question
  https://www.tradingview.com/news/gurufocus:63c5f795e094b:0-nvidia-rival-cerebras-faces-a-26-billion-question/
  > Nvidia Rival Cerebras Faces a $26 Billion Question Cerebras Systems CBRS stock plunged more than 8% Tuesday as renewed selling across semiconductor stocks exposed the AI chipmaker's vulnerability to shifting investor sentiment, despite its ambitious 2027 growth outlook.
- Tue 22 Dec | TradingKey | Cerebras Systems Ord Shs Class A (Proposed) Stock (CBRS) Moved Down by 9.34% on Dec 22: What Signal Does It Send?
  https://www.tradingkey.com/news/market-movers/262358289-market-movers-cbrs-20261222
  > Cerebras Systems Ord Shs Class A (Proposed) Stock (CBRS) Moved Down by 9.34% on Dec 22: What Signal Does It Send? Cerebras Systems Ord Shs Class A (Proposed) (CBRS) moved down by 9.34%. The Technology Equipment sector is down by 2.68%.
- Tue 22 Dec | MarketBeat | Cerebras Systems (NASDAQ:CBRS) Shares Down 8.6% - What's Next?
  https://www.marketbeat.com/instant-alerts/price-cerebras-systems-nasdaq-cbrs-shares-down-86-whats-next-2026-12-22/
  > Cerebras Systems (NASDAQ:CBRS) Shares Down 8.6% - What's Next? - Cerebras shares fell 8.6% to about $129.21, while trading volume was 91% below its average session volume. - Analysts’ consensus rating remains Buy with a $202.09 average price target, although TD Cowen and Mizuho recently cut their targets.
```

## Results to record (results_due.py)
- No new results waiting: every desk stock that reported in the period is recorded.
- lastResults written but set_results.py not run, so the P/E is still on the old quarter: TMGH, PHDC, SWDY, FWRY, HRHO, JUFO, ALCN, MFPC, EAST, EFIH, AMOC, SKPC, EFID.
- Already recorded: COMI, ABUK, ETEL, ORAS, CLHO, EMFD, BQDC, EGAL.

## Coming up (seven days)
- Nothing dated in the calendar.

## Views
    Views: nothing to change.

## Fair value
- Changed since the last run: EMFD +39% -> +41% (high -> medium); FWRY +8% -> -4% (low -> low); HALN new at -7%.
- Figures to check before trusting (a P/E under 3 or upside above 80%): ENGC (P/E 5.2, +112%), AMOC (P/E 4.1, +97%), MASR (P/E 4.6, +87%).
- Notes more than a month old: MASR, EXPA, MFPC, ORHD, EGAL, ABUK, COMI, PHDC, FWRY, ALCN, SWDY, EFIH, BTFH, CLHO, RMDA, JUFO, TMGH, ETEL, HRHO, CANA, MOIN.
- In the ten cheapest or dearest with no note: ENGC, ORWE, EMFD, ARCC, MCQE, PRDC, MTIE, ZMID, AMIA, VALU, ARAB.

## Due today
- Nothing beyond the daily steps.

## News leads by stock (stock_news.py; all leads for stocks that moved 2% or more, three for the rest)
News leads for the last 2 days, 2026-12-23. Open each story before using it.
## COMI  (8 leads)
- Wed 23 Dec | TradingView | Commercial International Bank - Egypt (CIB) S.A.E. Market Cap – EGX:COMI
  https://www.tradingview.com/symbols/EGX-COMI/financials-market-cap/
  (page: only 58 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Wed 23 Dec | بنكي | بطاقة الخصم المباشر — البنك التجاري الدولي-CIB
  https://www.bankygate.com/products/debit-cards/1608
  > بطاقة خصم مباشر بالجنيه المصري، تناسب المعاملات من رصيد الحساب، مع مراعاة رسوم السحب والإصدار وحدود الاستخدام الدولي. - حد السحب اليومي 4% بحد أدنى 20 ج.م - سهلة التحكم: اتحكم في مصروفاتك بسهولة من خلال اكثر من 1000 ماكينة صراف الي
- Tue 22 Dec | Arageek | Juhayna Secures EGP 1.73B From CIB to Grow Its Dairy Herd and Farms
  https://www.arageek.com/en/juhayna-secures-egp-1-73b-from-cib-to-grow-its-dairy-herd-and-farms
  > - Juhayna subsidiary Enmaa signed a medium-term financing deal with CIB. - The bank facility is worth more than USD 32 million. Enmaa for Agriculture & Livestock Development, one of its subsidiaries, has signed a medium-term financing agreement worth EGP 1.73 billion (USD 32.34M) with Commercial International Bank Egypt (CIB).
## TMGH  (6 leads)
- Tue 22 Dec | صدى البلد | طلعت مصطفى للتجزئة TMR تواصل توسعها في السوق المصري بافتتاح ثاني متاجر العلامة الإيطالية Calliope في مول مصر
  https://www.elbalad.news/7228433
  > في إطار استراتيجيتها للتوسع وتعزيز حضور العلامات التجارية العالمية في السوق المصري، أعلنت شركة طلعت مصطفى للتجزئة (TMR)، الشركة الرائدة في قطاع التجارة والتجزئة، عن افتتاح أحدث فروع العلامة الإيطالية العالمية Calliope في مول مصر، ليكون ثاني متاجر العلامة في مصر، بعد افتتاح الفرع الأول في سيتي سنتر ألماظة خلال شهر سبتمبر الماضي.
- Tue 22 Dec | جريدة حابي | طلعت مصطفى للتجزئة تفتتح ثاني متاجر Calliope الإيطالية في مصر
  https://hapijournal.com/2026/12/22/طلعت-مصطفى-للتجزئة-تفتتح-ثاني-متاجر-calliope/
  (same wording as the صدى البلد story above: one source, not two)
- Tue 22 Dec | almotawwer.com | طلعت مصطفى للتجزئة TMR تتوسع في السوق المصري بافتتاح المتجر الرئيسي لعلامة «Calliope» الإيطالية في مول مصر
  https://almotawwer.com/reports-and-issues/338582/
  > طلعت مصطفى للتجزئة TMR تتوسع في السوق المصري بافتتاح المتجر الرئيسي لعلامة «Calliope» الإيطالية في مول مصر
## ETEL  (1 leads)
- Tue 22 Dec | مباشر | المصرية للاتصالات (ETEL) - التقارير | مباشر
  https://www.mubasher.info/markets/EGX/stocks/ETEL/profile/reports
  (page: only 3 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## PHDC  (8 leads)
- Wed 23 Dec | آراب فاينانس | FRA nods to Palm Hills’ disclosure on EGP 33.8M capital reduction
  https://www.arabfinance.com/en/news/newdetails/fra-approves-palm-hills-developments-disclosure-on-capital-reduction
  (page: only 14 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Wed 23 Dec | مباشر | 14 يناير.. عمومية بالم هيلز تناقش خفض رأس المال وعقود تأجير تمويلي
  https://www.mubasher.info/news/21594454/14-يناير-عمومية-بالم-هيلز-تناقش-خفض-رأس-المال-وعقود-تأجير-تمويلي
  > القاهرة ـ مباشر: قالت شركة بالم هيلز للتعمير، إن الجمعية العامة غير العادية ستنعقد يوم الخميس الموافق 14 يناير 2027، لمناقشة تخفيض رأس المال المصدر عن طريق إعدام أسهم الخزينة.
- Tue 22 Dec | أصول مصر | بالم هيلز تقرر تخفيض رأس المال 33.9 مليون جنيه عبر إعدام أسهم خزينة
  https://www.osoulmisrmagazine.com/455407
  > بالم هيلز تقرر تخفيض رأس المال 33.9 مليون جنيه عبر إعدام أسهم خزينة وافقت الهيئة العامة للرقابة المالية على نشر تقرير إفصاح شركة بالم هيلز للتعمير، تمهيدًا لدعوة الجمعية العامة غير العادية للنظر في تخفيض رأس المال المُصدر والمدفوع للشركة بقيمة 33.9 مليون جنيه.
## SWDY  (3 leads)
- Wed 23 Dec | Wire & Cable India | Elsewedy Telecom Cables Signs Fibre Optic Supply Contract with Egypt’s EETC
  https://www.wirecable.in/elsewedy-telecom-cables-signs/
  > Elsewedy Telecom Cables has signed a new contract with Egyptian Electricity Transmission Company (EETC) to supply fibre optic solutions for connecting transformer substations across the Cairo region to Egypt’s national grid. The project aims to strengthen communication infrastructure and improve network reliability across the country’s power transmission system.
- Tue 22 Dec | UPPERNEWS | UAE Investor Reduces Stake in Egypt’s Elsewedy Electric by $106M
  https://news.uppersetup.com/uae-investor-reduces-stake-in-egypts-elsewedy-electric-by-106m/
  > A significant transaction in the regional investment landscape has emerged as a United Arab Emirates-based investor has decided to sell a portion of its stake in the prominent Egyptian cable manufacturer Elsewedy Electric.
- Tue 22 Dec | اخبارك نت | أفريكسيم بنك والسويدي للتكنولوجيا يدربان 145 شاباً أفريقياً خلال 2026 | أموال الغد
  http://akhbarak.net/news/details/49614627/4/أفريكسيم-بنك-والسويدي-للتكنولوجيا-يدربان-145-شابا-أفريقيا-خلال-2026-أموال-الغد
  > عززت أكاديمية البنك الأفريقي للتصدير والاستيراد «أفريكسيم بنك» وجامعة السويدي للتكنولوجيا وشركة السويدي إليكتريك شراكتها لتنمية مهارات الشباب الأفريقي وتأهيلهم لسوق العمل، بعدما أتاحت برامج التعاون المشترك فرص التدريب العملي وتنمية المهارات لنحو 145 شاباً وشابة خلال عام 2026، إلى جانب مشاركة 260 فريقاً من 15 دولة في البرنامج الأفريقي للابتكار في التكنولوجيا النظيفة.
## FWRY  (1 leads)
- Wed 23 Dec | Traders Union | Binance تطلق مدفوعات بالعملات الرقمية دون رسوم وخصمًا فوريًا بنسبة 10% عبر PayPay QR للزوار الدوليين إلى اليابان
  https://tradersunion.com/ar/news/brokers-news/show/4834040-binance-launches-crypto-payments-in/
  (page: did not load (403))
## ABUK  (3 leads)
- Wed 23 Dec | AD HOC NEWS | Abu Qir Fertilizers stock: Abu Qir 2 restarts after overhaul
  https://www.ad-hoc-news.de/boerse/news/nebenwerte/abu-qir-fertilizers-stock-abu-qir-2-restarts-after-overhaul/70696109
  > Abu Qir Fertilizers completed scheduled maintenance and equipment upgrades at its Abu Qir 2 plant, which returned to production on December 10, 2026, according to Egypt Oil & Gas. The company expects the work to support operating efficiency, production stability and higher output.
- Tue 22 Dec | جريدة الأهالي المصرية | أبوقير للأسمدة ووادي دجلة.. «لا غالب ولا مغلوب» في «دورى OrA»
  https://alahalygate.com/archives/376586
  > انتهت مواجهة أبوقير للأسمدة ووادي دجلة بالتعادل السلبي، في المباراة التي جمعت الفريقين على استاد برج العرب بالإسكندرية، ضمن منافسات الجولة الثانية عشرة من بطولة الدوري المصري الممتاز «دورى OrA». وفشل الفريقان في استغلال الفرص التي أتيحت لهما على مدار اللقاء، ليكتفي كل منهما بالحصول على نقطة واحدة، في ظل غياب الأهداف حتى صافرة النهاية.
- Tue 22 Dec | فيتو | تعادل سلبي بين وادي دجلة وأبوقير للأسمدة في الشوط الأول
  https://www.vetogate.com/5796847
  > تعادل سلبي بين وادي دجلة وأبوقير للأسمدة في الشوط الأول انتهى الشوط الأول من مباراة وادي دجلة وأبو قير للأسمدة بالتعادل السلبي بدون أهداف في إطار منافسات بطولة الدوري المصري الممتاز. تشكيل وادي دجلة لمواجهة أبوقير للأسمدة
## HRHO  (8 leads)
- Wed 23 Dec | Dealroom | EFG Hermes closes $178M Misr Life Insurance IPO on Egyptian Exchange
  https://app.dealroom.co/news/note/efg-hermes-closes-178m-misr-life-insurance-ipo-on-egyptian-exchange
  (page: did not load (403))
- Wed 23 Dec | Gulf Business | EFG Hermes completes $178m Misr Life Insurance IPO on Egyptian Exchange
  https://gulfbusiness.com/en/2026/news/efg-hermes-completes-178m-misr-life-insurance-ipo-on-egyptian-exchange/
  (page: did not load (403))
- Tue 22 Dec | Gulf Business | EFG Finance rebrands SME financing business as Esbaq
  https://gulfbusiness.com/en/2026/news/efg-finance-rebrands-sme-financing-business-as-esbaq/
  (page: did not load (403))
## CLHO  (1 leads)
- Tue 22 Dec | متن نيوز | من سد جوليوس نيريري إلى مستشفى كليوباترا.. 5 جوائز عالمية جديدة للمقاولون العرب
  https://www.matnnews.com/320606
  > من سد جوليوس نيريري إلى مستشفى كليوباترا.. 5 جوائز عالمية جديدة للمقاولون العرب
## JUFO  (6 leads)
- Wed 23 Dec | أهل مصر | المواد الغذائية: زيادة أسعار عصير جهينة وبيتي 20% بدءا من اليوم
  https://ahlmasrnews.com/news/economy/13512444/المواد-الغذائية-زيادة-أسعار-عصير-جهينة-وبيتي-20-بدءا-من-اليوم
  > قال حازم المنوفي، عضو شعبة المواد الغذائية بالاتحاد العام للغرف التجارية، إن أسعار عبوات العصائر من علامتين تجاريتين شهدت ارتفاعاً بنسبة 20% بدءاً من اليوم الأربعاء، بقيمة جنيهين للعبوة البالغ حجمها 235 مل.
- Wed 23 Dec | عالم المال | زيادة 20%.. ارتفاع أسعار عصير جهينة وبيتي بالأسواق اليوم
  https://alamalmal.net/article/946414/زيادة-20-ارتفاع-أسعار-عصير-جهينة-وبيتي
  > شهدت أسعار عبوات العصير التابعة لعلامتي «جهينة» و«بيتي» زيادة جديدة بالأسواق المحلية، اعتبارًا من اليوم الأربعاء 23 ديسمبر 2026، بنسبة بلغت نحو 20%، وذلك للعبوات سعة 235 مل. أسعار عصير جهينة وبيتي بعد الزيادة
- Wed 23 Dec | مجلة البوصلة الاقتصادية | زيادة 20%.. ارتفاع أسعار عبوات عصير جهينة وبيتي سعة 235 مل
  https://alboslanews.com/اقتصاد-مصر/زيادة-20-ارتفاع-أسعار-عبوات-عصير-جهينة-وبيتي-سعة-235-مل-432824
  > الأربعاء 23 ديسمبر 2026 - 14 رجب 1448 - 10:40 القاهرة ارتفاع أسعار عبوات عصير جهينة وبيتي سعة 235 مل الأربعاء 23 ديسمبر 2026 -09:10
## ALCN  (1 leads)
- Wed 23 Dec | AD HOC NEWS | Alexandria Container stock gets new port authority board representative
  https://www.ad-hoc-news.de/boerse/news/nebenwerte/alexandria-container-stock-gets-new-port-authority-board-representative/70696133
  > Alexandria Container and Cargo Handling said on December 17, 2026, that its board had been informed of the appointment of Major General Hisham Safwat Mohamed El-Sayed as the Alexandria Port Authority's representative. He replaces Rear Admiral Ehab Mohamed Salah Mahmoud, according to the Egyptian Exchange disclosure.
## MFPC  (1 leads)
- Tue 22 Dec | آراب فاينانس | موبكو تقفز بأرباحها إلى 12.139 مليار جنيه بنهاية سبتمبر 2026
  https://www.arabfinance.com/ar/news/newdetails/موبكو-تقفز-بأرباحها-إلى-12-مليار-جنيه-بنهاية-سبتمبر-2026
  (page: only 13 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## EAST  (1 leads)
- Mon 21 Dec | جريدة الاستثمار العربى | تعيين براندون لويس عضواً بمجلس إدارة الشرقية للدخان ممثلاً عن جلوبال للاستثمارات
  https://estsmararabe.com/تعيين-براندون-لويس-عضواً-بمجلس-إدارة-ا/
  > أعلنت شركة إيسترن كومباني تعيين السيد براندون لويس عضواً بمجلس إدارة الشركة، ممثلاً عن شركة جلوبال للاستثمارات القابضة المحدودة، خلفاً للسيد أحمد سعد الليثي ناصف.
## EFIH  (4 leads)
- Tue 22 Dec | almotawwer.com | «إي فاينانس» وإسلام الجمل يحصدان جائزتين في تكنوتايم للتميز 2026
  https://almotawwer.com/communications-and-technology/338620/
  > في إنجاز جديد يعكس دورها في تطوير البنية التحتية للاقتصاد الرقمي المصري، حصدت مجموعة إي فاينانس للاستثمارات المالية والرقمية جائزة الريادة في تكامل المنظومات المالية والرقمية، ضمن فعاليات الدورة الثانية من جوائز تكنوتايم للتميز 2026، التي أقيمت بالقاهرة برعاية وزارة الاتصالات وتكنولوجيا المعلومات للعام الثاني على التوالي.
- Tue 22 Dec | belbalady | «إي فاينانس» تحصد جائزة الريادة في تكامل المنظومات المالية والرقمية بتكنوتايم 2026 | بالبلدي
  https://belbalady.net/7736205
  > حصدت مجموعة «إي فاينانس» للاستثمارات المالية والرقمية جائزة «الريادة في تكامل المنظومات المالية والرقمية»، ضمن فعاليات الدورة الثانية من مؤتمر وحفل جوائز «تكنوتايم للتميز 2026»، تقديرًا لدورها في تطوير وتكامل البنية التحتية للخدمات المالية والرقمية في مصر.
- Tue 22 Dec | بوابة التكنولوجيا المالية | «إي فاينانس» تحصد جائزة الريادة في تكامل المنظومات المالية والرقمية بـ«تكنوتايم 2026»
  https://www.fintechgate.net/260855
  > «إي فاينانس» تحصد جائزة الريادة في تكامل المنظومات المالية والرقمية بـ«تكنوتايم 2026» حصدت مجموعة «إي فاينانس» للاستثمارات المالية والرقمية، جائزة «الريادة في تكامل المنظومات المالية والرقمية»، ضمن فعاليات الدورة الثانية من مؤتمر وحفل جوائز «تكنوتايم للتميز 2026»، تقديرًا لدورها في تطوير البنية التحتية للخدمات المالية والرقمية ودعم التحول الرقمي في مصر.
## EMFD  (1 leads)
- Tue 22 Dec | TradingView | Emaar Misr for Development SAE Market Cap – EGX:EMFD
  https://www.tradingview.com/symbols/EGX-EMFD/financials-market-cap/
  (page: only 54 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## BQDC  (8 leads)
- Wed 23 Dec | مدار الساعة | المدعى عليهم: أردنيون.. أقامها: بنك القاهرة عمان (أسماء) | مدار الساعة
  https://alsaa.net/article/660661/المدعى-عليهم-أردنيون-أقامها-بنك-القاهرة-عمان-أسماء
  (page: only 31 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Wed 23 Dec | www.mltzm.com | أفضل الخيارات لاستثمار 500 ألف جنيه في بنك القاهرة بين الشهادة والوديعة وحساب التوفير
  https://www.mltzm.com/28229
  > أفضل الخيارات لاستثمار 500 ألف جنيه في بنك القاهرة بين الشهادة والوديعة وحساب التوفير يقدم بنك القاهرة لأصحاب المدخرات فرصة لتحقيق عائد شهري يصل إلى 8541 جنيهًا عند استثمار 500 ألف جنيه. تتقدم شهادة «بريمو» الثلاثية متغيرة العائد قائمة الأوعية الأكثر عائدًا، حيث تقدم معدل فائدة يبلغ 20.5% سنويًا.
- Wed 23 Dec | www.youlyou.com | شهادة أم وديعة أم حساب توفير؟.. أين تستثمر 500 ألف جنيه في بنك القاهرة؟
  https://www.youlyou.com/126191
  > يمنح بنك القاهرة أصحاب المدخرات فرصة الحصول على عائد شهري يصل إلى 8541 جنيهًا عند استثمار 500 ألف جنيه من خلال مجموعة متنوعة من الأوعية الادخارية التي تشمل الشهادات متغيرة العائد والودائع لأجل وحسابات التوفير، مع اختلاف معدلات الفائدة ودوريات الصرف وفترات الاحتفاظ بالأموال، بما يتيح للعملاء اختيار المنتج الأنسب لاحتياجاتهم المالية.
## EGAL  (2 leads)
- Wed 23 Dec | TradingView | Egypt Aluminum Market Cap – EGX:EGAL
  https://www.tradingview.com/symbols/EGX-EGAL/financials-market-cap/
  > Current and historical market cap As of Dec 23, 2026, Egypt Aluminum market cap is 115.09 B EGP. It moves with the EGAL stock price and the number of shares outstanding — track both below alongside yearly changes to see what drives Egypt Aluminum valuation.
- Tue 22 Dec | Aluminium International Today | Egyptalum achieves 104% YoY profit increase
  https://aluminiumtoday.com/news/egyptalum-achieves-104-yoy-profit-increase
  > Egypt Aluminium Company (Egyptalum) reported a net profit of EGP 4.9 billion (USD 91 million) for the three months ended 30 September 2026. This growth was driven by higher financial investment income, foreign exchange gains, a stronger US dollar against the Egyptian pound, and higher average LME prices.
## EFID  (8 leads)
- Wed 23 Dec | جريدة البورصة | "إيديتا" توقع اتفاقية تصنيع لدى الغير لإنتاج مقرمشات "بيك"
  https://alborsaanews.com/2026/12/23/2015610
  > وقعت شركة إيديتا للصناعات الغذائية، اتفاقية تصنيع لدى الغير مع شركة “فيوتشر فودز للصناعات الغذائية”، لإنتاج المقرمشات المالحة ضمن عائلة منتجات “بيك”.
- Wed 23 Dec | بوابة التكنولوجيا المالية | «إيديتا» توقع اتفاقية مع «فيوتشر فودز» للتوسع في إنتاج المقرمشات بالسوق المصرية
  https://fintechgate.net/260913
  > زيادة الإنتاج دون استثمارات رأسمالية كبيرة «إيديتا» توقع اتفاقية مع «فيوتشر فودز» للتوسع في إنتاج المقرمشات بالسوق المصرية أعلنت شركة إيديتا للصناعات الغذائية عن توقيع اتفاقية تصنيع لدى الغير مع شركة «فيوتشر فودز للصناعات الغذائية»، للتوسع في إنتاج المقرمشات المالحة ضمن عائلة منتجات «بيك» (Bake)، لتلبية الطلب المتزايد في السوق المصرية. [Figures on the page: consolidated; nine months. Check which one each figure is.]
- Wed 23 Dec | أموال الغد | «إيديتا» توقع اتفاقية تصنيع لدى الغير لإنتاج مقرمشات «بيك» دون استثمارات رأسمالية كبيرة
  https://amwalalghad.com/2026/12/23/إيديتا-توقع-اتفاقية-تصنيع-لدى-الغير/
  (same wording as the جريدة البورصة story above: one source, not two)
## AAPL  (8 leads)
- Wed 23 Dec | Seeking Alpha | Apple: The Memory Crisis Is Handing It The Smartphone Market (NASDAQ:AAPL)
  https://seekingalpha.com/article/4979863-apple-the-memory-crisis-is-handing-it-the-smartphone-market
  (page: did not load (403))
- Wed 23 Dec | Nasdaq | Apple Is on Track to Be the Best "Magnificent Seven" Stock of 2026. History Says What the Year's Leader Usually Does Next.
  https://www.nasdaq.com/articles/apple-track-be-best-magnificent-seven-stock-2026-history-says-what-years-leader-usually
  (page: did not load (TimeoutError))
- Tue 22 Dec | Yahoo Finance | Why Apple Remains Matt Maley’s Favorite Big Tech Stock
  https://finance.yahoo.com/video/why-apple-remains-matt-maley-222130436.html
  > Miller Tabak chief market strategist Matt Maley sees room for a deeper market pullback, even as he identifies stocks he would buy. But the one I really like still here is Apple. Uh, they have 130 some odd or $136 billion of free cash flow. It's going to continue to be Apple.
## MSFT  (8 leads)
- Wed 23 Dec | Blockchain News | Microsoft (MSFT) Stock Price Prediction: Citi trims its target to $650 as MSFT holds above $456 support
  https://blockchain.news/news/20261223-price-prediction-target-msft-citi-trims-its-to-650-as
  > Price action is holding up, but the tape is not clean Microsoft (MSFT) is trading at $459.73, near the midpoint of its 24-hour range between $463.44 and $456.02. That puts the stock just above immediate support at $456.02 and the pivot point at $459.73, with stronger support sitting at $452.31.
- Wed 23 Dec | AD HOC NEWS | Microsoft stock EUR 428.60: 0.35% above Xetra close
  https://www.ad-hoc-news.de/boerse/news/vorboerse/microsoft-stock-eur-428-60-0-35-prozent-above-xetra-close/70696597
  > Microsoft operates across productivity software, intelligent cloud services and personal computing. On Xetra, the stock closed at EUR 427.10 on Tuesday, December 22, 2026. Microsoft business and market position Microsoft stock before Xetra
- Wed 23 Dec | TradingView | Choosing a benchmark - Microsoft against QQQ instead of SPY for NASDAQ:MSFT by chanceuponatrade
  https://www.tradingview.com/chart/MSFT/ZEcmzLRq-Choosing-a-benchmark-Microsoft-against-QQQ-instead-of-SPY/
  > Relative strength is only as useful as the comparison behind it. Most people compare a stock with SPY, the broad US market. The S&P 500 holds many sectors. This chart sets the benchmark to QQQ, a Nasdaq 100 fund, which is heavy in large technology names.
## NVDA  (8 leads)
- Wed 23 Dec | Forbes | Trump’s Plan B For Nvidia Stock
  https://www.forbes.com/sites/danrunkevicius/2026/12/23/trumps-plan-b-for-nvidia-stock/
  (page: did not load (403))
- Wed 23 Dec | Invezz | Nvidia stock: Huang hands NVDA shareholders a reason to be optimistic
  https://invezz.com/ie/news/2026/12/23/nvidia-stock-huang-hands-nvda-shareholders-a-reason-to-be-optimistic/
  > - Huang says chip rental model could create massive recurring revenue business. - Bernstein sees potentially better economics than outright chip sales. - StoneX estimates $31 billion in fiscal 2028 revenue could shift to rentals.
- Wed 23 Dec | The Motley Fool | Nvidia Co-Designed a 72-GPU Server for SpaceX Satellites. Here’s What That Means for the Chipmaker's Investors.
  https://www.fool.com/investing/2026/12/23/nvidia-co-designed-a-72-gpu-server-for-spacex-satellites-here-s-what-that-means-for-the-chipmaker-s-investors/
  > By Ryan Vanzo – - SpaceX plans to launch its first AI1 data center satellites in late 2027. - Musk's goal is to deploy up to 100 gigawatts of orbital compute a year, but outside analysts don’t expect meaningful scale until the 2030s.
- Wed 23 Dec | FinanceFeeds | Why Is Nvidia Stock Down Today? Chip Bill Waits on Trump
  https://financefeeds.com/why-nvidia-stock-fell-chip-export-bill-trump/
  > Nvidia stock fell 4.6% on Tuesday because Congress sent President Trump a bill that tightens exports of advanced AI chips, and he would not say whether he will sign it. The bill is not law yet, and Nvidia has not changed its guidance.
- Wed 23 Dec | TradingView | NVDA: Nvidia Stock Slides 4.6% After Credit Rating Downgrade Deepens Chip Export Troubles
  https://www.tradingview.com/news/tradingview:ca2847b86094b:0-nvda-nvidia-stock-slides-4-6-after-credit-rating-downgrade-deepens-chip-export-troubles/
- Wed 23 Dec | Yahoo Finance | Jensen Huang Strikes Bullish Tone On Nvidia Heading Into 2027 — Says Chip Rental Pivot Could Be ‘Fantastic’ For Shareholders
  https://finance.yahoo.com/markets/stocks/articles/jensen-huang-strikes-bullish-tone-050328290.html
- Wed 23 Dec | Briefs Finance | Trump's Nvidia Trades Amid CEO Turmoil
  https://www.briefs.co/news/trump-s-push-to-reinstall-jensen-huang-coincided-with-big-sw/
- Wed 23 Dec | Investor's Business Daily | Dow Jones Futures: Market Falls From Key Levels As Nvidia, Anthropic, AI Stocks Tumble; Fed Inflation Data Due
  https://www.investors.com/market-trend/stock-market-today/dow-jones-futures-market-falls-nvidia-anthropic-ai-stocks-tumble-fed-inflation-data/
## AMZN  (8 leads)
- Wed 23 Dec | www.mcgoo.com.au | Amazon Stock Jumps 1.19% To $272.83 As Shares Beat A Weaker Market — Inside Tuesday's Full Trading Range
  https://www.mcgoo.com.au/amazon-stock-jumps-1-19-to-272-83-as-shares-beat-a-weaker-market-inside-tuesdays-full-trading-range/
  > Amazon stock closed higher on Tuesday, December 22, with AMZN ending at $272.83, up 1.19%, outperforming a softer broader market into the US close at 4pm ET, or 2:30am IST on Wednesday, December 23. The shares traded between $269.88 and $273.02 during the session and finished close to the top of that range.
- Wed 23 Dec | Gotrade | Why Is Amazon Stock Up? AMZN Rises 1.2% to $272.83 (Dec 22)
  https://www.heygotrade.com/en/news/amazon-amzn-stock-news-december-23-2026/
  > AI-powered contentSome parts of this article are powered by AI. - Amazon (AMZN) closed at $272.83 on December 22, 2026, up 1.19%. - The stock finished 2.49 percentage points ahead of QQQ (Nasdaq-100 ETF) as chip stocks weighed on the market.
- Wed 23 Dec | BigGo Finance | Cramer's Christmas Stock Picks for Kids: SpaceX, Anthropic, Lilly, Amazon, Apple
  https://finance.biggo.com/news/3a2c0878-9770-4c1d-a885-8b8d8471e5e9
  > Cramer's Christmas Stock Picks for Kids: SpaceX, Anthropic, Lilly, Amazon, Apple CNBC's Jim Cramer on Tuesday offered parents a last-minute holiday gift idea that he said could outlast any toy: a basket of five individual stocks, plus an S&P 500 index fund, aimed at building wealth for children over the next 10 to 20 years.
## GOOGL  (8 leads)
- Wed 23 Dec | TIKR.com | Gemini Passes OpenAI and Anthropic in Daily Developer Spending on OpenRouter. Alphabet’s Price Cuts Are Working
  https://www.tikr.com/blog/gemini-passes-openai-and-anthropic-in-daily-developer-spending-on-openrouter-alphabets-price-cuts-are-working
  > - Alphabet (GOOG) surpassed OpenAI and Anthropic (ANT) in daily developer spending on OpenRouter on Nov. - Google’s new Gemini Helium model reduces estimated coding costs by 20% to 30%, while Anthropic’s Claude Opus 5.6 is narrowing the competitive gap.
- Tue 22 Dec | www.mcgoo.com.au | Alphabet Stock Price on 22 December 2026: Latest Close at $290.16 and Why Tuesday Traded Lower
  https://www.mcgoo.com.au/alphabet-stock-price-on-22-december-2026-latest-close-at-290-16-and-why-tuesday-traded-lower/
  > Alphabet Class A shares, listed on Nasdaq under the ticker GOOGL, closed at $290.16 on Monday 21 December 2026, up 2.72% from $282.49 at the previous close. During Tuesday’s session on 22 December, the stock traded around $288.14 at about 1.11pm Eastern Time, below Monday’s close, with the market still open.
- Tue 22 Dec | TIKR.com | OpenAI’s Opportunity Is to “Take Any Market Share Away From Google,” per Nilay Patel. Alphabet Has Everything to Lose
  https://www.tikr.com/blog/openais-opportunity-is-to-take-any-market-share-away-from-google-per-nilay-patel-alphabet-has-everything-to-lose
  > - Nilay Patel said on Decoder that OpenAI’s market opportunity is to take share from Google in consumer search and advertising. - Google Services, where Search sits, earned about 97% of Alphabet’s third-quarter operating income, so OpenAI is going after the core of Alphabet’s profit.
## META  (8 leads)
- Wed 23 Dec | AASTOCKS.com | Citi Names Meta (META.US), Amazon (AMZN.US), Alphabet (GOOGL.US) Among Top Picks for N America Internet in 2027, Bullish on AI Innovation Driving Growth
  https://www.aastocks.com/en/stocks/news/aafn-news/NOW.1560870/2
  > Citi published a research report stating that, in line with its 2027 outlook, its top picks for the North American internet sector in 2027 are Meta Platforms, Inc. (META.US)      , Amazon.com, Inc.
- Wed 23 Dec | Oninvest | Muse could end up costing Meta more than the market expects. Why does KeyBanc see this as a positive?
  https://en.oninvest.com/article/muse-could-end-up-costing-meta-more-than-the-market-expects-why-does-keybanc-see-this-as-a-positive
  > Muse could end up costing Meta more than the market expects. Why does KeyBanc see this as a positive? KeyBanc analysts lowered their price target for Meta shares, citing the projected increase in costs associated with developing the AI agent Muse / Photo: rblfmr / Shutterstock.com
- Wed 23 Dec | Briefs Finance | Meta Launches Muse Network, May Boost AI Compute and Raise Costs
  https://www.briefs.co/news/meta-launches-muse-network-may-boost-ai-compute-and-raise-co/
  > Meta Launches Muse Network, May Boost AI Compute and Raise Costs - Meta Platforms rolled out the Muse Network, a platform that lets Muse agents communicate with each other on behalf of their human users to coordinate things like calendars and planning.
## TSLA  (8 leads)
- Wed 23 Dec | TradingKey | Is Cathie Wood's Top Holding Tesla Still Worth Buying?
  https://www.tradingkey.com/analysis/stocks/us-stocks/262359092-tesla-stock-cathie-woods-top-ark-invest-holding-tradingkey
  > Is Cathie Wood's Top Holding Tesla Still Worth Buying? ARK Invest continues to increase its stake in Tesla, making it its largest holding by the end of September 2026.
- Wed 23 Dec | Benzinga | Tesla Model Y Is Back on Top in Europe: Elon Musk Has a Message for Toyota and Ford - Tesla (NASDAQ:TSLA)
  https://www.benzinga.com/markets/tech/26/12/64396370/elon-musk-celebrates-tesla-model-ys-status-as-worlds-best-selling-car-despite-costing-more-than-its-closest-rivals-as-european-sales-surge-132
  (page: did not load (403))
- Wed 23 Dec | Yahoo Finance | Moderna Is on Track for the Biggest S&P 500 Stock Gain Since Tesla’s 743% Rally in 2020, Says Market Commentator: Here’s What’s Driving It
  https://finance.yahoo.com/markets/stocks/articles/moderna-track-biggest-p-500-044214025.html
  > (NASDAQ:MRNA) is on track to finish 2026 as the best-performing stock in the S&P 500, driven by its personalized cancer vaccine, which could be the first of its kind to win regulatory approval. A Historic Year for Moderna
## JPM  (8 leads)
- Wed 23 Dec | TradingView | Key facts: Burberry stake hits 8.102586%; Frasers Group and JPMorgan Chase cross thresholds
  https://www.tradingview.com/news/tradingview:b3304be1d3b56:0-key-facts-burberry-stake-hits-8-102586-frasers-group-and-jpmorgan-chase-cross-thresholds/
  > Key facts: Burberry stake hits 8.102586%; Frasers Group and JPMorgan Chase cross thresholds Less than 1 min read - Frasers Group increased its Burberry stake to 8.102586% from 6.046357%. - Frasers Group and JPMorgan Chase reported crossing notification thresholds after transactions in Burberry financial instruments on Dec. 18; Burberry was notified on Dec.
- Wed 23 Dec | TradingView | Key facts: ITRK Vanguard disclosed 5.81%; BNP Paribas crossed threshold; JPMorgan Chase & Co. crossed threshold
  https://www.tradingview.com/news/tradingview:abaf0af028b82:0-key-facts-itrk-vanguard-disclosed-5-81-bnp-paribas-crossed-threshold-jpmorgan-chase-co-crossed-threshold/
  > Key facts: ITRK Vanguard disclosed 5.81%; BNP Paribas crossed threshold; JPMorgan Chase & Co. Less than 1 min read - Vanguard disclosed an 8,943,838-share interest, or 5.81%, and bought 20 shares at £59.35.
- Wed 23 Dec | FXStreet | Top analyst reports for JPMorgan chase, Palantir and caterpillar
  https://www.fxstreet.com/news/top-analyst-reports-for-jpmorgan-chase-palantir-and-caterpillar-202612230722
  (page: did not load (403))
## XOM  (8 leads)
- Tue 22 Dec | energynews.pro | TotalEnergies and ExxonMobil approve Papua LNG, a US$13.85 billion project
  https://energynews.pro/totalenergies-and-exxonmobil-approve-papua-lng-a-us1385-billion-project
  (page: only 8 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Tue 22 Dec | WZZM13.com | Nessel sues oil companies: BP, Chevron, Exxon Mobil, Shell and American Petroleum Institute
  https://www.wzzm13.com/article/money/nessel-sues-oil-companies-bp-chevron-exxon-mobil-shell-and-american-petroleum-institute/69-cb1f286f-a419-493d-a455-c24299884bbd
  > LANSING, Michigan — Five oil companies are the subject of an antitrust lawsuit filed by Michigan's attorney general on Tuesday in the 22nd Circuit Court in Washtenaw County.
- Tue 22 Dec | MarketBeat | ExxonMobil (NYSE:XOM) Shares Climb 1.8% - Time to Buy?
  https://www.marketbeat.com/instant-alerts/price-exxonmobil-nyse-xom-shares-climb-18-time-to-buy-2026-12-22/
  > ExxonMobil (NYSE:XOM) Shares Climb 1.8% - Time to Buy? - ExxonMobil shares rose 1.8% to $158.74 in Tuesday’s trading, though volume was 22% below its daily average.
## AVGO  (8 leads)
- Wed 23 Dec | www.mcgoo.com.au | Broadcom Stock Slides 2.71% To $388.94 As Chip Selloff Hits Wall Street — What Investors Are Watching Next
  https://www.mcgoo.com.au/broadcom-stock-slides-2-71-to-388-94-as-chip-selloff-hits-wall-street-what-investors-are-watching-next/
  > Broadcom stock closed lower on Tuesday, December 22, with AVGO ending at $388.94, down 2.71%, as a wider chip selloff weighed on technology shares into the US close at 4pm ET, which was 2:30am IST on Wednesday, December 23.
- Wed 23 Dec | TipRanks | Nvidia, AMD, and Broadcom Are Extending Losses in Overnight Trading After Trump’s Remarks on Chip Bill
  https://www.tipranks.com/news/chip-stocks-nvidia-amd-and-broadcom-are-extending-losses-in-overnight-trading-after-trumps-remarks-on-chip-bill
  (page: did not load (403))
- Wed 23 Dec | Barron's | Broadcom, Cisco, and Microsoft Are Among This AI Analyst’s Top Stock Picks
  https://www.barrons.com/articles/broadcom-cisco-microsoft-ai-chip-stock-picks-bc5415e9
  (page: did not load (401))
- Wed 23 Dec | Yahoo Finance | CoreWeave Is the Real Winner of Broadcom’s OpenAI Backstop, Not Oracle
  https://finance.yahoo.com/markets/stocks/articles/coreweave-real-winner-broadcom-openai-032520156.html
  > - Broadcom (AVGO:NASDAQ) has reportedly agreed to backstop most of the financing OpenAI needs to deploy its custom Jalapeño chip, and Oracle (ORCL:NYSE) rose on the news. - CoreWeave (CRWV:NASDAQ) has more to gain because it borrows against customer contracts, and those include about $22.4 billion with OpenAI.
- Wed 23 Dec | Yahoo Finance | SpaceX is reportedly working on its own AI chip with Broadcom — but Elon Musk says it's 'not true', at least for now
  https://finance.yahoo.com/technology/ai/articles/spacex-reportedly-working-own-ai-011000739.html
- Wed 23 Dec | GuruFocus | Broadcom Stock Gets Buy Upgrade on Custom AI Chip Potential
  https://www.gurufocus.com/news/9267592/broadcom-stock-gets-buy-upgrade-on-custom-ai-chip-potential
- Tue 22 Dec | Yahoo Finance | Why does Broadcom (AVGO) Rank Among the Top 10 Most Valuable Companies in the World?
  https://finance.yahoo.com/markets/stocks/articles/why-does-broadcom-avgo-rank-233329005.html
- Tue 22 Dec | Quantisnow | Bank Of Montreal (BMO): Autocallable notes tied to Netflix and Broadcom, 20% annual coupon
  https://www.quantisnow.com/insight/sec-form-fwp-filed-by-bank-of-montreal-6839188
## BRK.B  (8 leads)
- Wed 23 Dec | Pluang | Berkshire bought 3.8 million Delta shares, lifting its stake to 10.6%.
  https://pluang.com/en/news-feed/berkshire-beli-saham-delta-air-lines-senilai-308-juta-dolar
  (page: did not load (403))
- Wed 23 Dec | Money.ca | Warren Buffett turned a 60-year run into a 6,000,000% return — the lessons from his biggest wins you can still use
  https://money.ca/investing/investing-basics/warren-buffett-investing-lessons-biggest-wins
  > When Warren Buffett died on Dec. 1 at 96, one staggering number dominated the tributes: Berkshire Hathaway’s share value had soared more than 6,000,000% over six decades.
- Wed 23 Dec | Nasdaq | Greg Abel's Berkshire Spent $308.4 Million on Delta in 3 Days and Now Owns More Than 10% of the Airline
  https://www.nasdaq.com/articles/greg-abels-berkshire-spent-3084-million-delta-3-days-and-now-owns-more-10-airline
  (page: did not load (TimeoutError))
## WMT  (8 leads)
- Wed 23 Dec | AD HOC NEWS | Walmart stock at EUR 115.46, up 0.96% before Xetra
  https://www.ad-hoc-news.de/boerse/news/vorboerse/walmart-stock-at-eur-115-46-up-0-96-prozent-before-xetra/70696746
  > Walmart combines retail, wholesale and e-commerce through three main operating divisions. On Xetra, the stock closed at EUR 114.36 on Tuesday, December 22, 2026. - Walmart combines retail, wholesale and e-commerce through Walmart U.S., Walmart International and Sam's Club.
- Wed 23 Dec | Simply Wall St | Walmart (WMT) Is Back In Focus, So What Is Catching Attention Now?
  https://simplywall.st/stocks/us/consumer-retailing/nasdaq-wmt/walmart/news/walmart-wmt-is-back-in-focus-so-what-is-catching-attention-n
  > Walmart (WMT) is back in focus after a new Wet Brush, Goody, and Vera Bradley collaboration chose the retailer as its exclusive outlet, giving investors another small window into its broader omnichannel push.
- Wed 23 Dec | Simply Wall St | Procter & Gamble (PG) On Brand OS And Walmart Data Tie Up Looks Fully Valued
  https://simplywall.st/stocks/us/household/nyse-pg/procter-gamble/news/procter-gamble-pg-on-brand-os-and-walmart-data-tie-up-looks
  > Procter & Gamble (PG) is leaning hard into data driven marketing, rolling out its AI powered Brand OS platform, tying Walmart creator campaigns directly to sales, and mining daily inventory feeds from more than 300 retailers worldwide. Recent price action has reflected that AI and data push.
## V  (8 leads)
- Wed 23 Dec | GuruFocus | TCW Concentrated Large Cap Growth Fund's Visa Inc(V) Holding History
  https://www.gurufocus.com/guru-portfolio/TCW Concentrated Large Cap Growth Fund/V
  (page: did not load (403))
- Tue 22 Dec | Investor's Business Daily | Tech Stocks Slide As Washington Seeks Tighter Grip On Chip Exports; Shopify, Visa Near Buy Points
  https://www.investors.com/market-trend/the-big-picture/stock-market-ai-chip-export-controls-nasdaq-dow/
  (page read: it never names the company, so probably not about it: skip)
- Tue 22 Dec | MarketBeat | Visa (NYSE:V) Stock Price Up 1.4% - Time to Buy?
  https://www.marketbeat.com/instant-alerts/price-visa-nyse-v-stock-price-up-14-time-to-buy-2026-12-22/
  > Visa (NYSE:V) Stock Price Up 1.4% - Time to Buy? - Visa shares rose 1.4% to $438.74, while trading volume was 43% below its average. - Visa’s holiday spending data showed U.S.
- Tue 22 Dec | Yahoo Finance | Visa (V) Advances While Market Declines: Some Information for Investors
  https://finance.yahoo.com/markets/stocks/articles/visa-v-advances-while-market-214505465.html
  > Visa (V) closed the most recent trading day at $438.82, moving +1.41% from the previous trading session. This move outpaced the S&P 500's daily loss of 0.42%. At the same time, the Dow lost 0.04%, and the tech-heavy Nasdaq lost 1.08%.
- Tue 22 Dec | Investor's Business Daily | Nasdaq Falls From Key Level As Chips Dive; SpaceX, Guardant Health, Visa In Focus - Video
  https://www.investors.com/ibd-videos
- Tue 22 Dec | MarketWatch | Visa Inc. Cl A stock outperforms competitors on strong trading day
  https://www.marketwatch.com/data-news/visa-inc-cl-a-stock-outperforms-competitors-on-strong-trading-day-a0aee5d1-a52e7a53f678
- Tue 22 Dec | CryptoRank | Visa Tokenized Stock (Backpack Securities): Funding, Investors, Team and Key Events
  https://cryptorank.io/price/visa-tokenized-stock-backpack-securities
- Tue 22 Dec | TipRanks | Visa Stock (V) Gains 1.5% as 2026 U.S. Holiday Spending Grows 5% on 9.8% Online Sales Jump
  https://www.tipranks.com/news/visa-stock-v-gains-1-5-as-2026-u-s-holiday-spending-grows-5-on-9-8-online-sales-jump
## ORCL  (8 leads)
- Wed 23 Dec | blockchain.news | Oracle (ORCL) Stock Price Prediction: $118.54 price action steadies above pivot as analysts keep bullish targets in view
  https://blockchain.news/news/20261223-price-prediction-price-orcl-11854-action-steadies-above-pivot-as
  > What the tape is saying now Oracle (ORCL) is trading at $118.54 after a 0.52% move higher, with the stock working around a narrow $116.29 to $119.30 intraday range. That keeps the name close to its $118.04 pivot, just under immediate resistance at $119.80 and below stronger resistance at $121.05.
- Wed 23 Dec | www.mcgoo.com.au | Oracle Stock Falls 2.41% To $118.06 In A Chip-Led Tech Selloff — What Tuesday's Close Really Shows Us
  https://www.mcgoo.com.au/oracle-stock-falls-2-41-to-118-06-in-a-chip-led-tech-selloff-what-tuesdays-close-really-shows-us/
  > Oracle stock fell on Tuesday, December 22, closing at $118.06, down 2.41%, as technology shares came under pressure into the US close at 4pm ET, equivalent to 2:30am IST on Wednesday, December 23.
- Wed 23 Dec | AD HOC NEWS | Oracle's $263 Billion Lease Book Is the Real Test of Its AI Bet
  https://www.ad-hoc-news.de/boerse/news/unternehmensnachrichten/oracle-s-263-billion-lease-book-is-the-real-test-of-its-ai-bet/70696813
  > Oracle's funding arrangements for its AI data-center buildout are settled. What remains open is whether the customers will actually take the capacity. That distinction sits at the heart of a warning issued by Michael Burry, who flagged the risk of serious consequences for Oracle should its largest customer, OpenAI, run into trouble.
## COST  (8 leads)
- Wed 23 Dec | Simply Wall St | Costco Wholesale (COST) On Tariff Refund Price Cuts And Q1 Beat Looks Fully Valued
  https://simplywall.st/stocks/us/consumer-retailing/nasdaq-cost/costco-wholesale/news/costco-wholesale-cost-on-tariff-refund-price-cuts-and-q1-bea
  > Tariff refunds, price cuts and what they mean for Costco Wholesale (COST) shares Costco Wholesale (COST) has turned roughly US$489 million of tariff refunds into lower prices on high volume staples, pairing this move with strong first quarter results that have kept the stock in focus.
- Wed 23 Dec | Benzinga | Costco Shares Gain in Overnight Trading After Insider Sale Filing - Costco Wholesale (NASDAQ:COST)
  https://www.benzinga.com/markets/equities/26/12/64396837/costco-shares-gain-overnight-trading-insider-sale-filing
  (page: did not load (403))
- Tue 22 Dec | MarketBeat | Costco Wholesale (NASDAQ:COST) Stock Jumps 1.7% - Should You Buy?
  https://www.marketbeat.com/instant-alerts/price-costco-wholesale-nasdaq-cost-stock-jumps-17-should-you-buy-2026-12-22/
  > Costco Wholesale (NASDAQ:COST) Stock Jumps 1.7% - Should You Buy? - Costco shares rose 1.7% to $1,047.70. Analysts’ consensus rating is “Moderate Buy,” with an average price target of $1,118.34. - Latest quarterly results beat expectations: EPS was $5.66 versus $4.95 expected, revenue reached $75.77 billion, and sales grew 12.6% year over year.
## NFLX  (8 leads)
- Tue 22 Dec | Breitbart | Nolte: Netflix Stock Down 50 Percent Without Producing Hit Shows
  https://www.breitbart.com/entertainment/2026/12/22/nolte-netflix-stock-down-50-percent-without-producing-hit-shows/
  > A mere 18 months ago, a share of Netflix stock was valued at $132. Today, that same share is worth $63. Is Netflix in trouble?
- Tue 22 Dec | The Motley Fool | 3 Reasons Netflix Could Bounce Back in 2027
  https://www.fool.com/investing/2026/12/22/3-reasons-netflix-could-bounce-back-in-2027/
  > By Rick Orford – - Netflix's ad-supported plan has opened the service to price-conscious viewers and given advertisers a large audience, potentially adding a growth engine beyond subscriptions. - NFL games, WWE, and boxing give Netflix viewers a reason to tune in live, and the 2027 Women's World Cup could add to that.
- Tue 22 Dec | NewsBytes | Netflix shares 'Megaverse' sneak peek with Chiranjeevi and Haasan
  https://www.newsbytesapp.com/news/entertainment/netflix-shares-megaverse-sneak-peek-with-chiranjeevi-and-haasan/tldr
  (page: did not load (403))
- Tue 22 Dec | Simply Wall St | Netflix (NFLX) Climbed, What Is Driving Attention Now?
  https://simplywall.st/stocks/us/media/nasdaq-nflx/netflix/news/netflix-nflx-climbed-what-is-driving-attention-now
  > Netflix (NasdaqGS:NFLX) is back in focus after securing exclusive U.S. streaming rights to the 2030 and 2034 FIFA World Cups, a multi billion dollar push deeper into live sports and advertising.
- Tue 22 Dec | Seeking Alpha | Lawmakers take aim at Netflix's FIFA World Cup deal (NFLX)
  https://seekingalpha.com/news/4685886-lawmakers-take-aim-at-netflixs-fifa-world-cup-deal
- Tue 22 Dec | Admirals | Netflix Stock and the World Cup: Who Pays the Reported $4bn Bill?
  https://admiralmarkets.com/analytics/traders-blog/netflix-stock-world-cup-2030-2034-us-rights
- Tue 22 Dec | Newsmax | Netflix Stock Plunges 50% as Hit Shows Prove Elusive
  https://www.newsmax.com/finance/streettalk/netflix-stock-amazon-prime-video/2026/12/22/id/1280429/
- Tue 22 Dec | TheStreet | Netflix stock looks cheap, but there’s a catch
  https://www.thestreet.com/investing/stocks/netflix-stock-looks-cheap-but-theres-a-catch
## INTC  (8 leads)
- Wed 23 Dec | TradingView | Key facts: Intel sees U.S. take 9.9% stake; reportedly gets chip commitments; faces suit
  https://www.tradingview.com/news/tradingview:57a039ffc075e:0-key-facts-intel-sees-u-s-take-9-9-stake-reportedly-gets-chip-commitments-faces-suit/
  > Key facts: Intel sees U.S. take 9.9% stake; reportedly gets chip commitments; faces suit Less than 1 min read government converted $5.7B in unpaid CHIPS Act grants and $3.2B from Secure Enclave into 433.3M Intel shares, taking a 9.9% passive stake.
- Wed 23 Dec | Money Morning | Intel Is Collecting China AI Chip Commitments Nvidia Can't Fill
  https://moneymorning.com/2026/12/23/intel-crescent-island-china-ai-commitments-nvidia-gap-december-2026
  > Intel Is Collecting China AI Chip Commitments Nvidia Can't Fill Nvidia (NVDA) spent Tuesday getting hit from two sides. The stock fell about 4.6%. Intel (INTC) got a different headline on the same day.
- Wed 23 Dec | TradingView | Intel Corporation Stock 12‑Month Price Target Cut to $85.47, Implies 50% Upside
  https://www.tradingview.com/news/tradingview:04960ba672900:0-intel-corporation-stock-12-month-price-target-cut-to-85-47-implies-50-upside/
  > Intel Corporation Stock 12‑Month Price Target Cut to $85.47, Implies 50% Upside Less than 1 min read - According to estimates from 40 analysts, Intel Corporation stock's average price target has fallen from $86.92 to $85.47, with forecasts ranging from $50 to $160 per share
- Wed 23 Dec | Investing.com South Africa | Tencent, Alibaba gain on reports of potential $22 bln Intel AI chip deal
  https://za.investing.com/news/stock-market-news/tencent-alibaba-gain-on-reports-of-potential-22-bln-intel-ai-chip-deal-4642043
  (page: did not load (403))
- Wed 23 Dec | Seeking Alpha | Asia markets diverge: Nikkei falls on BOJ rate-hike signals; Hang Seng jumps on Intel AI chip news
  https://seekingalpha.com/news/4685988-asia-markets-diverge-nikkei-falls-on-boj-rate-hike-signals-hang-seng-jumps-on-intel-ai-chip-news
- Wed 23 Dec | Oninvest | Top Stories This Morning: Trump on Chips, Intel Overtakes Nvidia, and the CIA Helps OpenAI and Anthropic
  https://en.oninvest.com/article/top-stories-this-morning-trump-on-chips-intel-overtakes-nvidia-and-the-cia-helps-openai-and-anthropic
- Wed 23 Dec | Briefs Finance | Intel Wins Orders for 2M+ Crescent Island Chips
  https://www.briefs.co/news/intel-wins-commitments-for-over-two-million-crescent-island/
- Wed 23 Dec | Reuters | EXCLUSIVE: Intel wins major China AI chip commitments as Nvidia falters
  https://www.reuters.com/world/china/intel-wins-major-china-ai-chip-commitments-nvidia-falters-2026-12-22/
## LLY  (8 leads)
- Wed 23 Dec | AD HOC NEWS | Eli Lilly and Co. stock at EUR 1,241.20, up 0.42%
  https://www.ad-hoc-news.de/boerse/news/vorboerse/eli-lilly-and-co-stock-at-eur-1-241-20-up-0-42-prozent/70696591
  > Eli Lilly develops and commercializes human medicines across several therapeutic areas. On Xetra, the stock closed at EUR 1,236.00 on Tuesday, December 22, 2026. Eli Lilly business and market position Eli Lilly and Co.
- Wed 23 Dec | Minichart | Eli Lilly (LLY) Doubles Down on Shareholder Returns with 15% Dividend Hike and $30B Buyback Authorization
  https://www.minichart.com.sg/2026/12/23/mc-hkex-9361c64183f425bf2e287d2c90d9e4e9-eli-lilly-lly-doubles-down-on-shareholder-returns-with-15-dividend-hike-and-30b-buyback-authorization/
  > Eli Lilly Raises Quarterly Dividend 15% and Authorizes $30 Billion Share Repurchase Program Eli Lilly and Company (NYSE: LLY) disclosed in a Form 8-K filed with the U.S.
- Wed 23 Dec | Yahoo Finance | Should Oral GLP 1 Approval Require Action From Eli Lilly (LLY) Investors?
  https://finance.yahoo.com/healthcare/articles/oral-glp-1-approval-require-020954726.html
  > - Edison Scientific and PeptiDream disclosed new or expanded research collaborations with Eli Lilly, while Lilly ended its Foghorn oncology alliance and secured US and EU approvals for Foundayo, an oral GLP-1 therapy for obesity and type 2 diabetes.
Read 87 lead pages for you (logged in the research log); open a page only where the excerpt is not enough.
- No leads: ORAS, AMOC, SKPC.
