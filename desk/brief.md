# Desk brief, Tuesday, December 8, 2026

Built by run_data.py. Work for the run, not for publication.

## Steps
- **intraday**: ok in 287s (GitHub Actions). GLOBAL week and month: hourly from TradingView, brent, gold_usd, dxy, btc
- **rates**: ok in 1s (GitHub Actions). Rates: VIX to 2026-12-07 (23.26); Treasury yields to 2026-12-07 (10-year 5.01%).
- **valuation**: ok in 24s (GitHub Actions). LLY: $1.34tn, P/E (last 12 months) 44.7, Forecast P/E (fiscal 2026) 40.0 (the four quarters to Sep 2026)
- **movers**: ok in 9s (GitHub Actions). Market values: 39 of 39 updated
- **calendar**: ok in 235s (GitHub Actions). 2027-02-18 MSFT dividend 0.98  declared 2026-12-02
- **indicators**: ok in 0s (GitHub Actions). indicators: 49 series; EGX30 mixed, RSI 52.4
- **fairvalue**: ok in 1s (GitHub Actions). fair value: 53 stocks, k 16.3%, median P/E 9.8; cheapest AMOC +103%, MASR +80%, ORWE +78%; dearest ARAB -65%, LCSW -68%, BTFH -72%
- **views**: ok in 0s (GitHub Actions). 2026-12-05-nasdaq-lags-dow: open -> on track
- **results**: ok in 59s (GitHub Actions). 
- **news**: ok in 125s (GitHub Actions). 
- **leads**: ok in 74s (GitHub Actions). 
- **sources**: english.mubasher.info: 4 failed, 0 needed a retry (fetch_movers.py); query2.finance.yahoo.com: 4 failed, 0 needed a retry (fetch_intraday.py); data.sec.gov: 7 failed, 0 needed a retry (results_due.py); news.google.com: 0 failed, 10 needed a retry.

## Since the last desk (2026-12-06, closes as of 2026-12-04)
- EGX sessions to cover: 2026-12-06, 2026-12-07. Flows still missing for: 2026-12-06, 2026-12-07 (add each to desk/flows.json, with its links).
- News leads reach back 3 days. Write the sections, stories and stock news across every session since the last desk, not only the latest one; the movers of the sessions in between are under "missed" below.

## What moved (latest close against the one before)
- EGX30 51,325.30 (+1.01%); EGX70 EWI 17,381.40 (-0.63%); USD/EGP 54.12 (+0.23%); Gold 21K 5,930.00 (+0.17%); Brent 89.89 (-1.90%); S&P 500 7,222.54 (-1.02%); Nasdaq 23,826.04 (-1.49%); Bitcoin 47,515.00 (+8.51%)
- Since the last desk's closes (2026-12-04): EGX30 +0.82%; EGX70 EWI -0.63%; USD/EGP +0.44%; Gold 21K +2.77%; Brent -3.28%; S&P 500 -2.48%; Nasdaq -3.82%
- Desk stocks that moved 3% or more (each needs its leads opened and a stock line in the research log): TSLA -10.3%, NVDA -5.6%, INTC -4.9%, META +4.0%, ORAS +3.8%.
- Trend and momentum worth a mention (description only, never a reason on its own):
    - ABUK: Turning down: below both its 50-day average (13.0% under) and its 200-day (11.5% under), though the 50-day is still above the 200-day; RSI 37, neither stretched nor washed out; momentum turned up today (MACD crossed its signal line).
    - CLHO: In a downtrend: below its 50-day average, which is below the 200-day; RSI 39, neither stretched nor washed out; momentum turned down today (MACD crossed its signal line).

## Movers that still need a reason (top five each way, 5% or more)
- EGX MBEG (MB for Engineering & Contracting) +19.1%; EGX ICFC (International Co. for Fertilizers & Chemicals) +9.9%; EGX GTWL (Golden Textiles & Clothes Wool) +9.3%; EGX TANM (Tanmiya for Real Estate Investment) +8.8%; EGX LKGP (The Holding Company for Financial Investment - The Lakah Group) +7.3%; US MOD (Modexus Solutions) +32.6%; US RBLX (Roblox) +8.0%; US COIN (Coinbase Global) +7.9%; US CHTR (Charter Communications) +6.5%; US DASH (DoorDash) +5.4%; US SNDK (Sandisk) -11.4%; US TSLA (Tesla) -10.4%; US SAIL (SailPoint) -10.3%; US RBRK (Rubrik) -9.9%; US BE (Bloom Energy) -9.4%

Leads for them (open before using; never guess a reason):
```
EGX: Mubasher's list failed (HTTP Error 401: Unauthorized); reading the session from TradingView
EGX: 2026-12-07 (TradingView's closes; Mubasher's list refused), 191 stocks
EGX week and month: EGX stocks trading at least EGP 1m a day on average (199)
US: 2026-12-07, 836 companies
US week and month: US companies worth $10bn or more (835)
EGX30 heatmap: 2026-12-07, 31 members
US heatmap: 2026-12-07, 100 members
Market values: 39 of 39 updated

# EGX 2026-12-07
## MBEG +19.1%  MB for Engineering & Contracting
- no headlines found
## ICFC +9.9%  International Co. for Fertilizers & Chemicals
- no headlines found
## GTWL +9.3%  Golden Textiles & Clothes Wool
- no headlines found
## TANM +8.8%  Tanmiya for Real Estate Investment
- no headlines found
## LKGP +7.3%  The Holding Company for Financial Investment - The Lakah Group
- no headlines found
## SCFM -4.2%  South Cairo & Giza Mills & Bakeries
- no headlines found
## COPR -3.7%  Cooper for Commercial Investment & Real Estate Development
- no headlines found
## SCTS -3.2%  Sues Canal Co. for Technology Settling
- no headlines found
## AMER -3.2%  Amer Group Holding
- no headlines found
## RAYA -3.0%  Raya Holding for Financial Investments
- no headlines found

# US 2026-12-07
## MOD +32.6%  Modexus Solutions
- Tue 08 Dec | GuruFocus | Modexus Solutions Inc (MOD) Shares Surge 32.6% -- What GF Score of 85 Tells Investors
  https://www.gurufocus.com/news/9243395/modexus-solutions-inc-mod-shares-surge-326-what-gf-score-of-85-tells-investors
  (page: did not load (403))
- Mon 07 Dec | GuruFocus | Modexus Solutions (MOD) Valuation Review: Is the Stock Modestly Overvalued?
  https://www.gurufocus.com/news/9243181/modexus-solutions-mod-valuation-review-is-the-stock-modestly-overvalued
  (page: did not load (403))
- Mon 07 Dec | GuruFocus | Modexus Solutions Inc (MOD) Stock Price, Trades & News
  https://www.gurufocus.com/stock/MOD/summary?ref=bigmove-hub
  (page: did not load (403))
- Mon 07 Dec | Investor's Business Daily | Samsung Nears $15 Billion Acquisition Of Modexus; Stock Soars 38%
  https://www.investors.com/news/samsung-modexus-modine-manufacturing-ai-data-center/
  > Shares of the industrial HVAC company Modexus Solutions (MOD) jumped more than 30% on Monday after its rumored $15 billion acquisition by Samsung Electronics (SSNLF) appeared imminent. The stock had been up almost 50% earlier on Monday morning. Samsung Electronics' Korean-listed shares fell 1.8% during Monday's Korea Exchange session.
## RBLX +8.0%  Roblox
- Tue 08 Dec | 매일경제 | Roblox, the ‘Game Company of Choice for Elementary Schoolers,’ Joins the Ranks of AI Beneficiaries ... Shares Soar 44% in Three Months
  https://www.mk.co.kr/en/it/12228656
  > Roblox, one of the world’s most popular games, has been played at least once by virtually every elementary school student and remains a favorite among children. The game is surging on the stock market amid the artificial intelligence boom.
- Tue 08 Dec | TIKR.com | Bank of America’s $80 Target Says Roblox’s Selloff Went Too Far
  https://www.tikr.com/blog/bank-of-americas-80-target-says-robloxs-selloff-went-too-far
  > - Bank of America upgraded Roblox to Buy from Neutral and raised its price target to $80 from $48, about 34% above Friday’s close. - The firm says AI tools that cut the cost of making games give Roblox’s integrated platform the lead in a race Unity is also in.
- Mon 07 Dec | GuruFocus | Roblox Corp (RBLX) Stock Up 8.0% and Still Undervalued -- GF Score: 79/100
  https://www.gurufocus.com/news/9243179/roblox-corp-rblx-stock-up-80-and-still-undervalued-gf-score-79100
  (page: did not load (403))
- Mon 07 Dec | Stock Titan | A proposed sale involves Roblox (RBLX) shares with a market value of $16.5M.
  https://www.stocktitan.net/sec-filings/RBLX/144-roblox-corp-sec-filing-7b9826afed87.html
  > Roblox: Baszucki foundation proposes 276,375-share sale Sentiment and the balance of points Rhea-AI Sentiment reads the wording of the document, how positive or negative its language is on a 1 to 5 scale.
## COIN +7.9%  Coinbase Global
- Tue 08 Dec | Simply Wall St | Coinbase (COIN) Stock Looks Pricey Despite Its Code Red Security Push
  https://simplywall.st/stocks/us/diversified-financials/nasdaq-coin/coinbase-global/news/coinbase-coin-stock-looks-pricey-despite-its-code-red-securi
  > Coinbase Global has seen its stock fall back sharply, even as crypto headlines keep it in the spotlight.
- Tue 08 Dec | Yahoo Finance | Coinbase Global, Inc. (COIN) Stock Forecasts
  https://finance.yahoo.com/research/reports/MS_0P0001M2C4_AnalystReport_1796666847000/
  (page: only 4 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Tue 08 Dec | Yahoo! Finance Canada | Coinbase Global, Inc. (COIN) Stock Forecasts
  https://ca.finance.yahoo.com/research/reports/MS_0P0001M2C4_AnalystReport_1796666847000
  (page: only 4 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Mon 07 Dec | JournalArta | Coinbase (COIN) surges 7.92% to $98.55, with $91.32 support still in focus
  https://journalarta.com/en/2026/12/08/coinbase-coin-surges-7-92-to-98-55-with-91-32-support-still-in-focus/
  > Coinbase (COIN) surges 7.92% to $98.55, with $91.32 support still in focus Coinbase Global (COIN) surged 7.92% to $98.55 on Monday, December 7, 2026, rebounding from its $91.32 52-week low on elevated volume while remaining deep in bear-market territory below its 50-day moving average.
## CHTR +6.5%  Charter Communications
- Tue 08 Dec | TradingView | CHTR Stock Jumps 6% At Close: Charter CEO Sees No ‘Material Impact’ From SpaceX’s Starlink Yet, Touts $3B In Cox Merger Savings
  https://www.tradingview.com/news/stocktwits:eb457fcc2094b:0-chtr-stock-jumps-6-at-close-charter-ceo-sees-no-material-impact-from-spacex-s-starlink-yet-touts-3b-in-cox-merger-savings/
  > CHTR Stock Jumps 6% At Close: Charter CEO Sees No ‘Material Impact’ From SpaceX’s Starlink Yet, Touts $3B In Cox Merger Savings - Winfrey said that in a rural-specific footprint, while Charter has not lost customers to SpaceX’s Starlink, it has seen a slower penetration curve as it has expanded.
- Tue 08 Dec | GuruFocus | Charter Communications Inc (CHTR) Stock Up 6.5% and Still Undervalued -- GF Score: 74/100
  https://www.gurufocus.com/news/9243331/charter-communications-inc-chtr-stock-up-65-and-still-undervalued-gf-score-74100
  (page: did not load (403))
- Mon 07 Dec | GuruFocus | Charter Communications (CHTR) Stock: A Hidden Value Trap? Unpacking the Risks and Rewards
  https://www.gurufocus.com/news/9243160/charter-communications-chtr-stock-a-hidden-value-trap-unpacking-the-risks-and-rewards
  (page: did not load (403))
- Mon 07 Dec | GuruFocus | Charter Communications (CHTR) Shares Rebound 6% as Cox Integration Gains Traction
  https://www.gurufocus.com/news/9243026/charter-communications-chtr-shares-rebound-6-as-cox-integration-gains-traction
  (page: did not load (403))
## DASH +5.4%  DoorDash
- Tue 08 Dec | Financial-News.co.uk | DoorDash-Wing Drone Delivery Partnership Expands to Seven Cities
  https://www.financial-news.co.uk/doordash-wing-drone-delivery-partnership-expands-to-seven-cities/
  > (DASH) and Alphabet’s drone-delivery unit Wing are expanding their partnership to seven new US cities, the companies said on 7 December 2026. The rollout covers Houston, Cincinnati, Detroit, Kansas City, Orlando, Phoenix and Philadelphia, taking the service to ten metro areas once it launches in 2027, according to Axios.
- Mon 07 Dec | GuruFocus | Is It Too Late to Buy DoorDash Inc (DASH) After 5.4% Rally? GF Value Says Undervalued
  https://www.gurufocus.com/news/9243137
  (page: did not load (403))
- Mon 07 Dec | Stock Titan | A trust lists DoorDash (DASH) shares worth $3.43M for a proposed sale.
  https://www.stocktitan.net/sec-filings/DASH/144-door-dash-inc-sec-filing-9905ebf335fb.html
  > DoorDash director Fang signs 20,000-share sale notice Sentiment and the balance of points Rhea-AI Sentiment reads the wording of the document, how positive or negative its language is on a 1 to 5 scale. Andy Fang signed a DoorDash, Inc.
- Mon 07 Dec | TipRanks | DoorDash initiated with a Hold at Stifel
  https://www.tipranks.com/news/the-fly/doordash-initiated-with-a-hold-at-stifel-thefly-news
  (page: did not load (403))
## SNDK -11.4%  Sandisk
- Tue 08 Dec | Pluang | Sandisk shares fell 11% as investors weighed sl...
  https://pluang.com/en/news-feed/saham-sandisk-usai-anjlok-tertekan-harga-memori-dan-persaingan-ymtc
  (page: did not load (403))
- Tue 08 Dec | Nasdaq | Is Sandisk Stock a Buy After Its Dec. 7 Plunge?
  https://www.nasdaq.com/articles/sandisk-stock-buy-after-its-dec-7-plunge
  (page: did not load (403))
- Tue 08 Dec | JournalArta | Sandisk (SNDK) at risk of testing $73.61 after 11.35% drop to $90.83
  https://journalarta.com/en/2026/12/08/sandisk-sndk-at-risk-of-testing-73-61-after-11-35-drop-to-90-83/
  > Sandisk (SNDK) at risk of testing $73.61 after 11.35% drop to $90.83 Sandisk Corporation shares face renewed downside pressure toward 20-day support at $73.61 after plunging 11.35% to $90.83 on Monday, December 7, as warnings over peaking NAND flash memory prices deepened the stock's bear-market decline. [Figures on the page: first half; one quarter. Check which one each figure is.]
- Tue 08 Dec | Gotrade | Sandisk Stock (SNDK) Falls 11.4% on Bernstein Memory Note (Dec 7)
  https://www.heygotrade.com/en/news/sandisk-sndk-stock-news-december-8-2026/
  > AI-powered contentSome parts of this article are powered by AI. - Sandisk (SNDK) fell 11.35% to $90.83 on December 7, 2026, finishing 9.78 percentage points behind QQQ (Nasdaq-100 ETF).
## TSLA -10.4%  Tesla
- Tue 08 Dec | TradingView | TSLA: Tesla Stock Plunges 10% as Blockbuster $3.5 Trillion SpaceX Merger Talks Collapse
  https://www.tradingview.com/news/tradingview:cb6e780ea094b:0-tsla-tesla-stock-plunges-10-as-blockbuster-3-5-trillion-spacex-merger-talks-collapse/
  > TSLA: Tesla Stock Plunges 10% as Blockbuster $3.5 Trillion SpaceX Merger Talks Collapse - Tesla stock plunges more than 10% Tesla investors are now left to reassess the company's prospects as a standalone business. 💔 A $3.5 trillion marriage that wasn't meant to be
- Tue 08 Dec | BeInCrypto | Why the Tesla-SpaceX Merger Failed and What Comes Next for Both
  https://beincrypto.com/why-tesla-spacex-merger-failed/
  (page: did not load (403))
- Tue 08 Dec | AI: Reset to Zero | AI: SpaceX + Tesla, ‘No Cigar’. Now Piece by Piece? AI-RTZ #1294
  https://michaelparekh.substack.com/p/ai-spacex-tesla-no-cigar-now-piece
  (page: did not load (403))
- Tue 08 Dec | Morning Brew | SpaceX and Tesla won’t be merging after all
  https://www.morningbrew.com/stories/spacex-and-tesla-will-not-be-merging-after-all
  > Elon Musk’s two biggest companies won’t be joining forces. The potential merger between rocket outfit SpaceX and automobile maker Tesla was called off yesterday when negotiating teams could not come to terms on a deal that would have bolstered Musk’s foothold in AI.
## SAIL -10.3%  SailPoint
- Tue 08 Dec | The Globe and Mail | Analysts Offer Insights on Technology Companies: SailPoint, Inc. (SAIL) and Salesforce (CRM)
  https://www.theglobeandmail.com/investing/markets/stocks/CRM/pressreleases/9180180/analysts-offer-insights-on-technology-companies-sailpoint-inc-sail-and-salesforce-crm/
  > Analysts Offer Insights on Technology Companies: SailPoint, Inc. (SAIL) and Salesforce (CRM) There’s a lot to be optimistic about in the Technology sector as 2 analysts just weighed in on SailPoint, Inc. Baird analyst Shrenik Kothari maintained a Buy rating on SailPoint, Inc.
- Mon 07 Dec | TIKR.com | Rubrik Sinks 10%, SailPoint Down 10% as Pricey Cybersecurity Stocks Show “Their Own Vulnerabilities”
  https://www.tikr.com/blog/rubrik-sinks-10-sailpoint-down-10-as-pricey-cybersecurity-stocks-show-their-own-vulnerabilities
  > - Rubrik shares fell 10% today, its second double-digit drop in a week, as SailPoint, Fortinet and Cloudflare sold off with tech. - With no news of its own, Rubrik fell on the sector’s high valuations.
- Mon 07 Dec | GuruFocus | SailPoint (SAIL) Stock Is Down 10.8% Today: Cybersecurity Rally Fades
  https://www.gurufocus.com/news/9242966/sailpoint-sail-stock-is-down-108-today-cybersecurity-rally-fades
  (page: did not load (403))
- Mon 07 Dec | Investing.com Australia | SailPoint faces earnings test: Can AI pipeline drive ARR beat? By Investing.com
  https://au.investing.com/news/stock-market-news/sailpoint-faces-earnings-test-can-ai-pipeline-drive-arr-beat-93CH-4818059
  (page: did not load (403))
## RBRK -9.9%  Rubrik
- Tue 08 Dec | Investing.com | Rubrik director Ravi Mhatre reports $261,362 stock sale
  https://www.investing.com/news/insider-trading-news/rubrik-director-ravi-mhatre-reports-261362-stock-sale-93CH-5072435
  (page: did not load (403))
- Tue 08 Dec | Yahoo Finance | Rubrik (RBRK) Shares Lose Momentum as Investors React
  https://finance.yahoo.com/markets/stocks/articles/rubrik-rbrk-shares-lose-momentum-034605399.html
  > (NYSE:RBRK) is one of the 10 Stocks Investors Are Rushing to Dump. Shares in Rubrik dropped by 10 percent on Monday to close at $110.47 apiece as investors took profits from last week's double-digit gains.
- Tue 08 Dec | MarketBeat | Insider Selling: Rubrik (NYSE:RBRK) Director Sells 2,180 Shares of Stock
  https://www.marketbeat.com/instant-alerts/insider-insider-selling-rubrik-nyse-rbrk-director-sells-2180-shares-of-stock-2026-12-07/
  > Insider Selling: Rubrik (NYSE:RBRK) Director Sells 2,180 Shares of Stock - Rubrik director Ravi Mhatre sold 2,180 shares for about $261,360, reducing his direct holdings by 1.59% to 134,827 shares. - Rubrik shares fell 10.1% to $110.32 in Monday trading.
- Mon 07 Dec | GuruFocus | Rubrik Inc (RBRK) Shares Fall 9.9% -- What GF Score of 61 Tells Investors
  https://www.gurufocus.com/news/9243322/rubrik-inc-rbrk-shares-fall-99-what-gf-score-of-61-tells-investors
  (page: did not load (403))
## BE -9.4%  Bloom Energy
- Tue 08 Dec | Yahoo Finance | Why Bloom Energy Stock Is Gaining Attention Over A SpaceX Data Center Proposal
  https://finance.yahoo.com/markets/stocks/articles/why-bloom-energy-stock-gaining-020842879.html
  > - Bloom Energy is at the center of a proposed plan to supply 4.3 GW of fuel cells for a US$24b SpaceX AI data center in Texas, supported by reported quarterly revenue growth of 122% year over year and rising demand from power constrained data centers.
- Tue 08 Dec | EnergyNow.com | NIMBY Pushback to Data Centers a Boon for Bloom Energy, CEO Says
  https://energynow.com/2026/06/nimby-pushback-to-data-centers-a-boon-for-bloom-energy-ceo-says/
  (page: did not load (403))
- Tue 08 Dec | Simply Wall St | What Questions Does Bloom Energy (BE) Face After A New Legal Probe?
  https://simplywall.st/stocks/us/capital-goods/nyse-be/bloom-energy/news/what-questions-does-bloom-energy-be-face-after-a-new-legal-p/amp
  > - Bloom Energy (NYSE:BE) faces a new legal probe as Kahn Swick & Foti, LLC reviews conduct of its officers and directors. - The inquiry follows reports alleging Bloom Energy sourced scandium from China through multiple channels rather than previously indicated suppliers.
- Mon 07 Dec | GuruFocus | Bloom Energy (BE) Valuation Check: Is the Stock Significantly Overvalued?
  https://www.gurufocus.com/news/9243171/bloom-energy-be-valuation-check-is-the-stock-significantly-overvalued
  (page: did not load (403))
```

## Results to record (results_due.py)
## Out and not yet recorded: write lastResults, and for an Egyptian stock run set_results.py
### CLHO
- Mon 07 Dec | ايكونومي بلس | أرباح "مستشفى كليوباترا" تتراجع 6.3% خلال الربع الثالث بضغط من مصروفات التمويل
  https://economyplusme.com/ar/news/34684
  > أرباح "مستشفى كليوباترا" تتراجع 6.3% خلال الربع الثالث بضغط من مصروفات التمويل تراجع صافي أرباح شركة "مستشفى كليوباترا" خلال الربع الثالث بنحو 6.3% على أساس سنوي ليسجل نحو 252.02 مليون جنيه، مقابل 268.96 مليون جنيه في الربع المقارن من العام الماضي، وفقا للقوائم المالية المجمعة للشركة المعلن عنها اليوم. [Figures on the page: consolidated; nine months; one quarter. Check which one each figure is.]
- Mon 07 Dec | أموال الغد | أرباح «مستشفى كليوباترا» تتراجع 23% إلى 647.8 مليون جنيه خلال 9 أشهر رغم نمو الإيرادات 31.5%
  https://amwalalghad.com/2026/12/07/أرباح-مستشفى-كليوباترا-تتراجع-23-إلى-647-8/
  > أظهرت القوائم المالية المجمعة لشركة «مستشفى كليوباترا» تراجع صافي أرباحها خلال أول 9 أشهر من عام 2026 بنسبة 23% على أساس سنوي، رغم ارتفاع الإيرادات بنسبة 31.55%. وأوضحت الشركة، في إفصاح لبورصة مصر اليوم الاثنين، أنها سجلت صافي ربح مجمعًا بقيمة 647.80 مليون جنيه خلال الفترة من يناير حتى نهاية سبتمبر 2026، مقابل أرباح بلغت 838.92 مليون جنيه خلال الفترة المقارنة من عام 2025. [Figures on the page: standalone; consolidated; nine months; one quarter. Check which one each figure is.]
- Mon 07 Dec | مانكيش نت | تراجع صافي أرباح مستشفى كليوباترا إلى 647.80 مليون جنيه في 2026
  https://mangish.net/تراجع-صافي-أرباح-مستشفى-كليوباترا-إلى-64/
  > مستشفى كليوباترا شهدت خلال أول تسعة أشهر من العام الحالي تراجعاً في صافي أرباحها بنسبة 23% مقارنة بنفس الفترة من العام الماضي، بالرغم من ارتفاع الإيرادات. ففي الإفصاح الذي قدمته الشركة إلى البورصة المصرية، أعلنت أنها حققت صافي ربح مجمع يصل إلى 647.80 مليون جنيه مصري في الفترة من يناير حتى نهاية سبتمبر 2026، وذلك مقابل 838.92 مليون جنيه في الفترة المناظرة من 2025. تراجع أرباح مستشفى كليوباترا [Figures on the page: standalone; consolidated; nine months; one quarter. Check which one each figure is.]
- Mon 07 Dec | شبكة تواصل الإخبارية | أرباح كليوباترا تتراجع 22.8% رغم نمو الإيرادات 31.6%.. والحديد والصلب تقفز 159.5%
- lastResults written but set_results.py not run, so the P/E is still on the old quarter: TMGH, PHDC, SWDY, FWRY, HRHO, JUFO, ALCN, MFPC, EAST, EFIH, AMOC, SKPC, EFID.
- Already recorded: COMI, ABUK, ETEL, ORAS, EMFD, BQDC, EGAL.

## Coming up (seven days)
- 2026-12-09 AVGO results (expected)
- 2026-12-10 COST results (expected)  <- write its preview
- 2026-12-11 WMT dividend
- 2026-12-14 META dividend
- 2026-12-14 ORCL results (expected)

## Views
    2026-12-05-nasdaq-lags-dow: open -> on track

## Fair value
- Changed since the last run: CSAG +29% -> +33% (low -> medium); JUFO -12% -> +5% (medium -> high); PHAR -11% -> -3% (medium -> low); EGCH -3% -> -18% (low -> medium).
- Figures to check before trusting (a P/E under 3 or upside above 80%): AMOC (P/E 4.5, +103%).
- In the ten cheapest or dearest with no note: ORWE, MCQE, EMFD, CSAG, MTIE, MHOT, EGCH, ZMID, AMIA, BINV, ARAB.

## Due today
- Nothing beyond the daily steps.

## News leads by stock (stock_news.py; all leads for stocks that moved 2% or more, three for the rest)
News leads for the last 3 days, 2026-12-08. Open each story before using it.
## COMI  (8 leads)
- Mon 07 Dec | https://www.youlyou.com/ | بنك CIB يقود تحالفا من 7 بنوك لتمويل مشروع حماية شاطئ شرق الإسكندرية بـ10.02 مليار جنيه
  https://www.youlyou.com/112075
  > 1- قاد البنك التجاري الدولي تحالفًا مصرفيًا يضم 7 بنوك لتوفير تمويل مشترك بقيمة 10.02 مليار جنيه لصالح شركة قاصد خير 2- تبلغ حصة البنك التجاري الدولي في التمويل 4.28 مليار جنيه، بينما يساهم البنك الأهلي المصري بملياري جنيه 3- يشارك بنك التعمير والإسكان بمبلغ 1.25 مليار جنيه، والبنك العربي الأفريقي الدولي بـ990 مليون جنيه
- Mon 07 Dec | صدى البلد | شهادة 40 من البنك التجاري الدولي
  https://www.elbalad.news/keyword/1449192
  (page: only 42 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Mon 07 Dec | جريدة إسكان مصر | تحالف مصرفي بقيادة «CIB» يوفر تمويلًا بقيمة 10.02 مليار جنيه لتنفيذ مشروع حماية شاطئ شرق الإسكندرية
  https://www.iskanmisr.com/88906/تحالف-مصرفي-بقيادة-CIB-يوفر-تمويلا-بقيمة-1002-مليار-جنيه-لتنفيذ-مشروع-حماية-شاطئ-شرق-الإسكندرية
  > تحالف مصرفي بقيادة «CIB» يوفر تمويلًا بقيمة 10.02 مليار جنيه لتنفيذ مشروع حماية شاطئ شرق الإسكندرية
## TMGH  (8 leads)
- Tue 08 Dec | بوابة بلوم | فيديوجراف.. حكاية أرض على النيل من مقر حزبي إلى جوهرة طلعت مصطفى
  https://bloom-gate.com/فيديو/فيديوجراف-حكاية-أرض-على-النيل-من-مقر-ح/
  > حكاية أرض على النيل من مقر حزبي إلى جوهرة طلعت مصطفى
- Tue 08 Dec | جريدة المال | طلعت مصطفى تستهدف استقبال 3 ملايين سائح سنويا بفنادقها.. وتتوسع في البيع الرقمي عبر منصتها الإلكترونية
  https://almalnews.com/2151828/طلعت-مصطفى-تستهدف-استقبال-3-ملايين-سائح/
  > تستهدف مجموعة طلعت مصطفى القابضة TMG مضاعفة عدد السائحين الذين تستقبلهم فنادقها سنويًا إلى 3 ملايين خلال السنوات الثلاث المقبلة، مقابل نحو 1.5 مليون حاليًا، بحسب عمر هشام طلعت مصطفى، الرئيس التنفيذي لتطوير الأعمال بالمجموعة، وعضو غرفة التطوير العقاري باتحاد الصناعات، ورئيس الاتحاد المصري للجولف. طلعت مصطفى تستهدف استقبال 3 ملايين سائح سنويا بفنادقها..
- Mon 07 Dec | المصري اليوم | «طلعت مصطفى» تفاجئ السوق باستهداف مبيعات«سنوية» 700 مليار جنيه بحلول 2031
  https://www.almasryalyoum.com/news/details/4431898
  > «طلعت مصطفى» تفاجئ السوق باستهداف مبيعات«سنوية» 700 مليار جنيه بحلول 2031
- Mon 07 Dec | Billionaires.Africa | Egyptian billionaire Hisham Talaat Moustafa advances 17.5 million-square-metre Baghdad city project
  https://www.billionaires.africa/2026/12/07/egyptian-billionaire-hisham-talaat-moustafa-advances-17-5-million-square-metre-baghdad-city-project/
  > Egyptian billionaire Hisham Talaat Moustafa is advancing plans for a major economic city in Baghdad, as his real estate group deepens its expansion into Iraq with a proposed development spanning approximately 17.5 million square metres. The project, which would cover about 7,000 Iraqi dunams, is expected to combine residential neighbourhoods, commercial properties and entertainment facilities.
- Mon 07 Dec | أصول مصر | الأسهم العقارية بالبورصة المصرية.. طلعت مصطفى وبالم هيلز تتصدران الارتفاعات الإثنين
  https://www.osoulmisrmagazine.com/454334
- Mon 07 Dec | Billionaires.Africa | Investor Memo: The Triple — Hisham Talaat Moustafa's Plan to Triple TMG's Revenue by 2031, a $1 Billion Nile Hotel Deal and What the Market Is Paying Today
  https://www.billionaires.africa/2026/12/07/investor-memo-the-triple-hisham-talaat-moustafas-plan-to-triple-tmgs-revenue-by-2031-a-1-billion-nile-hotel-deal-and-what-the-market-is-paying-today/
- Mon 07 Dec | Tourism Daily News | طلعت مصطفى تراهن على 3 ملايين سائح خلال 3 سنوات وقفزة في الغرف الفندقية
  https://tourismdailynews.com/2026/12/07/طلعت-مصطفى-تراهن-على-3-ملايين-سائح-خلال-3/
- Mon 07 Dec | عربي21 | هل أصبح طلعت مصطفى واجهة أعمال السيسي على طريقة حسين سالم ومبارك؟
  https://arabi21.com/storyamp/1807543/هل-أصبح-طلعت-مصطفى-واجهة-أعمال-السيسي-على-طريقة-حسين-سالم-ومبارك
## ETEL  (8 leads)
- Mon 07 Dec | SubTel Forum | Telecom Egypt Lands New Red Sea Cable at Sharm El Sheikh
  https://subtelforum.com/telecom-egypt-lands-red-sea-cable-sharm-el-sheikh/
  > Telecom Egypt Lands New Red Sea Cable at Sharm El Sheikh Publication Staff, Telecom Egypt Telecom Egypt completed both landings of its Sharm El Sheikh–Ras Ghareb submarine cable, the operator said December 5. This was the first cable landing at Telecom Egypt’s newly established Sharm El Sheikh site.
- Mon 07 Dec | اليوم السابع | ما مستقبل استثمارات المصرية للاتصالات في فودافون مصر؟.. تامر المهدي يجيب
  https://www.youm7.com/story/2026/12/7/ما-مستقبل-استثمارات-المصرية-للاتصالات-في-فودافون-مصر-تامر-المهدي/7646600
  > تثير حصة الشركة المصرية للاتصالات في فودافون مصر تساؤلات بشأن مستقبلها، في ظل خطط الشركة للتوسع في الاستثمارات الرقمية ومراكز البيانات والحوسبة السحابية، واستهداف تعزيز مركزها المالي والتحول من صافي الدين إلى صافي النقدية خلال السنوات الخمس المقبلة، وهو ما يطرح تساؤلات حول إمكانية توظيف قيمة هذه الحصة في تمويل التوسعات الجديدة.
- Mon 07 Dec | اليوم السابع | كيف تخطط المصرية للاتصالات للتحول من صافي الدين إلى صافي النقدية خلال 5 سنوات؟
  https://www.youm7.com/story/2026/12/7/كيف-تخطط-المصرية-للاتصالات-للتحول-من-صافي-الدين-إلى-صافي/7646624
  > تضع الشركة المصرية للاتصالات تحسين مركزها المالي وتعزيز قدرتها على تمويل التوسعات الاستثمارية ضمن أولويات استراتيجيتها خلال السنوات المقبلة، مستهدفة التحول من صافي الدين إلى صافي النقدية خلال خمس سنوات، بالتوازي مع مواصلة ضخ استثمارات في تطوير الشبكة وتحديث البنية التحتية للاتصالات.
- Mon 07 Dec | اليوم السابع | المصرية للاتصالات تستهدف توصيل الألياف الضوئية إلى 65% من الوحدات بحلول 2030
  https://www.youm7.com/story/2026/12/7/المصرية-للاتصالات-تستهدف-توصيل-الألياف-الضوئية-إلى-65-من-الوحدات/7646618
  > تستهدف الشركة المصرية للاتصالات التوسع في توصيل خدمات الألياف الضوئية إلى المنازل، لتصل نسبة الوحدات المتصلة بهذه التكنولوجيا إلى ما بين 60 و65% بحلول عام 2030، في إطار خطتها لتطوير البنية التحتية الرقمية ورفع كفاءة خدمات الإنترنت الثابت في مصر.
- Mon 07 Dec | followict | «الأهلي فاروس»: إيرادات المصرية للاتصالات من الكابلات البحرية مرشحة لتجاوز 225 مليون دولار في 2027
  https://followict.news/الأهلي-فاروس-إيرادات-المصرية-للاتص/
- Mon 07 Dec | Tech Review Africa | Telecom Egypt marks first subsea cable landing at New Sharm El Sheikh landing point
  https://techreviewafrica.com/news/8715/telecom-egypt-marks-first-subsea-cable-landing-at-new-sharm-el-sheikh-landing-point
- Mon 07 Dec | Developing Telecoms | Telecom Egypt announces two subsea cable landings
  https://developingtelecoms.com/telecom-technology/optical-fixed-networks/21241-telecom-egypt-announces-two-subsea-cable-landings.html
- Mon 07 Dec | TechAfrica News | Telecom Egypt Completes New Subsea Cable Landings at Sharm El Sheikh and Ras Ghareb
  https://techafricanews.com/2026/12/07/telecom-egypt-subsea-cable-landings-sharm-el-sheikh-ras-ghareb/
## PHDC  (3 leads)
- Mon 07 Dec | أصول مصر | الأسهم العقارية بالبورصة المصرية.. طلعت مصطفى وبالم هيلز تتصدران الارتفاعات الإثنين
  https://www.osoulmisrmagazine.com/454334
  > الأسهم العقارية بالبورصة المصرية.. طلعت مصطفى وبالم هيلز تتصدران الارتفاعات الإثنين ارتفعت غالبية أسهم الشركات العقارية المدرجة بالبورصة المصرية في ختام تعاملات جلسة اليوم الإثنين، إذ صعدت أسهم 7 شركات، مقابل تراجع 3 أسهم. تصدر سهما طلعت مصطفى وبالم هيلز للتعمير قائمة الأسهم العقارية الأكثر ارتفاعاً، بنسبة 2.97% لكل منهما؛
- Mon 07 Dec | آراب فاينانس | بالم هيلز تقرر تخفيض رأس المال
  https://www.arabfinance.com/en/news/1863
  (page: only 9 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Sat 05 Dec | CNBC عربية | بالم هيلز المصرية تستهدف 750 مليار جنيه مبيعات بمشروع "رأس الحكمة"
  https://www.cnbcarabia.com/151507
  (page: only 0 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## SWDY  (8 leads)
- Mon 07 Dec | Billionaires.Africa | Billionaire Ahmed Elsewedy's company opens Saudi 220kV line
  https://www.billionaires.africa/2026/12/07/egyptian-billionaire-ahmed-elsewedys-elsewedy-electric-starts-making-220kv-cable-parts-in-saudi/
  > Elsewedy Electric, the Cairo-listed cable and power equipment maker run by Egyptian billionaire Ahmed Elsewedy, has started producing high-voltage cable accessories rated up to 220 kilovolts in Saudi Arabia. The company's Saudi unit, Elsewedy Electric KSA, said in a statement on Dec.
- Mon 07 Dec | 25h.app | أكاديمية السويدي للتعليم الفني والتدريب المهنى (STA) تحتفل بتخريج 730 خريجًا و تطلق استراتيجيتها الجديدة لخمس سنوات القادمة
  https://25h.app/2026/12/07/أكاديمية-السويدي-للتعليم-الفني-والتد/
  > القاهرة، احتفلت أكاديمية السويدي للتعليم الفني والتدريب المهنى (STA)، التابعة لمؤسسة السويدي إليكتريك، بتخريج الدفعة الثالثة عشرة من طلابها لعام 2026، التي تضم 730خريجًا في تخصصات فنية متنوعة من فروع الأكاديمية وتكريم أوائل الخريجين على مستوى الجمهورية، خلال حفلها السنوي الذي أقيم بمركز المنارة للمؤتمرات الدولية، بالتزامن مع مرور 15 عامًا على تأسيس الأكاديمية.
- Mon 07 Dec | AD HOC NEWS | Elsewedy Electric stock: Egypt unit wins EGP 550 million deal
  https://www.ad-hoc-news.de/boerse/news/nebenwerte/elsewedy-electric-stock-egypt-unit-wins-egp-550-million-deal/70651194
  > Elsewedy Electric stock is in focus after Gulf Construction reported on Saturday, December 5, that a subsidiary had signed a contract for an industrial district substation in Port Said, Egypt. The turnkey engineering, procurement and construction agreement is worth EGP 550 million.
## ORAS  (6 leads)
- Tue 08 Dec | شبكة تواصل الإخبارية | أوراسكوم كونستراكشون توزع أسهم الاندماج الجديدة على مساهمي OCI
  https://twaslnews1.twaslnews.com/9089477/
  (page: did not load (403))
- Tue 08 Dec | www.youlyou.com | أوراسكوم كونستراكشون تبدأ توزيع الأسهم الجديدة الناتجة عن الاندماج مع OCI على المساهمين
  https://www.youlyou.com/112360
  > 1- أوراسكوم كونستراكشون تبدأ توزيع الأسهم الجديدة الناتجة عن الاندماج مع OCI. 2- التوزيع يشمل المساهمين المستحقين الذين استكملوا الإجراءات. 3- الأسهم متاحة للتداول في سوق أبوظبي اعتبارا من اليوم 8 ديسمبر. 4- الأسهم غير الموزعة مودعة لدى شركة أبوظبي للإيداع المركزي. 5- تقيد الأسهم في حسابات باقي المساهمين فور استكمال الإجراءات
- Tue 08 Dec | Mubasher | "أوراسكوم كونستراكشون" تبدأ توزيع أسهم اندماج "OCI" اليوم
  https://www.mubasher.info/news/21591639/أوراسكوم-كونستراكشون-تبدأ-توزيع-أسهم-اندماج-OCI-اليوم
  > القاهرة - مباشر: أعلنت شركة أوراسكوم كونستراكشون بي إل سي، بدء توزيع الأسهم الجديدة الناتجة عن عملية الاندماج مع شركة "أو سي أي إن في" (OCI) على المساهمين المستحقين.
- Tue 08 Dec | TradingView | Orascom Construction Confirms Distribution Of New Shares To Eligible OCI Shareholders
  https://www.tradingview.com/news/reuters.com,2026:newsml_FWN47J000:0-orascom-construction-confirms-distribution-of-new-shares-to-eligible-oci-shareholders/
  (page: only 18 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Mon 07 Dec | https://www.youlyou.com/ | أوراسكوم كونستراكشون وبلتون الأكثر ارتفاعا.. أسعار الأسهم القيادية بالبورصة اليوم
  https://www.youlyou.com/112037
- Mon 07 Dec | Wisevoter | OCI Sets Orascom Construction Share Distribution Ratio
  https://wisevoter.com/world/2026/12/07/oci-orascom-construction-share-distribution
## FWRY  (1 leads)
- Sun 06 Dec | مقالات نيوز - | سهم فوري وأبوقير للأسمدة يقودان ارتفاعات الأسهم القيادية بالبورصة اليوم
  https://ar.mqalat.nl/43816/
  > 1- تصدر سهم أبوقير للأسمدة ارتفاعات الأسهم القيادية بالبورصة المصرية، بنسبة 4.97% ليغلق عند 72.45 جنيه 2- ارتفع سهم فوري لتكنولوجيا البنوك والمدفوعات الإلكترونية بنسبة 4.02% مسجلا 18.62 جنيه 3- قاد سهم مستشفى كليوباترا التراجعات بنسبة 2.66% ليغلق عند 13.91 جنيه، تلاه سهم مصر الجديدة للإسكان بنسبة 2.16% عند 6.34 جنيه
## ABUK  (6 leads)
- Mon 07 Dec | Mubasher | مباشر | هاني جنينة: دمج "موبكو" و"أبوقير للأسمدة" قد يخفض تكلفة دعم الصناعة
  https://www.mubasher.info/news/21591578/هاني-جنينة-دمج-موبكو-و-أبوقير-للأسمدة-قد-يخفض-تكلفة-دعم-الصناعة
  > القاهرة - مباشر: قال رئيس قطاع البحوث في شركة "الأهلي فاروس"، هاني جنينة، إن دمج شركتي "موبكو" و"أبوقير للأسمدة" قد يسهم في خفض تكلفة دعم صناعة الأسمدة على الموازنة المصرية.
- Mon 07 Dec | آراب فاينانس | %11.89 نموًا بأرباح أبوقير للأسمدة بنهاية 2024
  https://www.arabfinance.com/ar/news/22403
  (page: only 10 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Sun 06 Dec | مقالات نيوز - | سهم فوري وأبوقير للأسمدة يقودان ارتفاعات الأسهم القيادية بالبورصة اليوم
  https://ar.mqalat.nl/43816/
  > 1- تصدر سهم أبوقير للأسمدة ارتفاعات الأسهم القيادية بالبورصة المصرية، بنسبة 4.97% ليغلق عند 72.45 جنيه 2- ارتفع سهم فوري لتكنولوجيا البنوك والمدفوعات الإلكترونية بنسبة 4.02% مسجلا 18.62 جنيه 3- قاد سهم مستشفى كليوباترا التراجعات بنسبة 2.66% ليغلق عند 13.91 جنيه، تلاه سهم مصر الجديدة للإسكان بنسبة 2.16% عند 6.34 جنيه
- Sun 06 Dec | عالم المال | «جولدن تكس» يخطف الأضواء و«أبوقير للأسمدة» ضمن أبرز الرابحين بختام تعاملات البورصة
  https://alamalmal.net/article/945078/«جولدن-تكس»-يخطف-الأضواء-و«أبوقير-للأسمدة»-ضمن
  > تباين أداء الأسهم بالبورصة المصرية في ختام تعاملات جلسة اليوم الأحد 6 ديسمبر 2026، حيث تصدر سهم «جولدن تكس للأصواف» قائمة الأسهم الأكثر ارتفاعاً بعدما صعد بنسبة 19.99% ليغلق عند 49.70 جنيه.
- Sat 05 Dec | مصر الآن | أبوقير للأسمدة تخسر 5.6 مليار جنيه من قيمتها السوقية بعد إعلان الحكومة دراسة دمجها مع موبكو
  https://misrelaan.com/article/145602/أبوقير-للأسمدة-تخسر-56-مليار-جنيه-من-قيم
- Sat 05 Dec | مقالات نيوز - | أبوقير للأسمدة تفقد 5.7 مليار جنيه من قيمتها السوقية بعد أنباء الدمج مع موبكو – مقالات نيوز
  https://ar.mqalat.nl/37238/
## HRHO  (8 leads)
- Sun 06 Dec | مجلة أرقام | إي إف جي هيرميس تنفذ طروحات بمليار دولار في مصر وتستهدف 6 طروحات جديدة خلال 2027
  https://arqam.news/614879/
  > تواصل إي إف جي هيرميس، بنك الاستثمار التابع لمجموعة إي إف جي القابضة، تعزيز نشاطها في سوق المال المصرية، بعدما نجحت في تنفيذ 4 طروحات عامة أولية بالبورصة المصرية خلال عام 2026، بقيمة إجمالية بلغت نحو مليار دولار، مع استهداف إدارة ما بين 5 و6 طروحات جديدة خلال عام 2027، حال انحسار التوترات الجيوسياسية.
- Sat 05 Dec | جريدة البورصة | «إي إف جي هيرميس» تنفذ 4 طروحات بمليار دولار خلال 2026
  https://alborsaanews.com/2026/12/05/2011439
  > قاد بنك الاستثمار «إي إف جي هيرميس» نشاط الطروحات العامة الأولية في البورصة المصرية خلال 2026، بعدما أدار 4 طروحات بقيمة إجمالية بلغت نحو مليار دولار، فيما يتوقع إدارة ما بين 5 و6 طروحات جديدة خلال 2027، حال انحسار التوترات الجيوسياسية.
- Sat 05 Dec | فيتو | «إي إف جي هيرميس الدولية » تتصدر تعاملات شركات السمسرة الأسبوعية بالبورصة
  https://www.vetogate.com/5784960
  > «إي إف جي هيرميس الدولية » تتصدر تعاملات شركات السمسرة الأسبوعية بالبورصة كشف التقرير الأسبوعي للبورصة المصرية عن أعلى 20 شركة وساطة مالية من حيث قيمة التداول (شاملة السوق الرئيسي، وخارج المقصورة، وسوق الشركات الصغيرة والمتوسطة)، حيث استحوذت الشركات الخمس الكبرى على نصيب الأسد من إجمالي التداولات بنسب تجاوزت 68%.
- Sat 05 Dec | خاص عن مصر | مصر تستهدف 6 طروحات جديدة في البورصة خلال 2027 بقيادة "إي إف جي هيرميس"
  https://aboutmsr.com/مصر-تستهدف-6-طروحات-جديدة-في-البورصة-خلا/
  > تترقب سوق المال المصرية موجة جديدة من الطروحات خلال عام 2027، مع توقعات «إي إف جي هيرميس» بتنفيذ ما بين 5 و6 اكتتابات جديدة في البورصة، مقارنة بـ4 طروحات شهدها السوق خلال 2026، بقيمة إجمالية بلغت نحو مليار دولار، في مؤشر على استمرار اهتمام الشركات والمستثمرين بسوق رأس المال المصرية رغم التحديات الجيوسياسية التي أثرت ...
- Sat 05 Dec | جريدة المال | إي إف جي هيرميس تتوقع تنفيذ 6 طروحات جديدة خلال 2027 وتقود انتعاشة الطروحات في مصر بمليار دولار
  https://almalnews.com/2151640/إي-إف-جي-هيرميس-تتوقع-تنفيذ-6/
- Sat 05 Dec | برس بي | إي إف جي هيرميس تقود انتعاشة الطروحات في مصر بمليار دولار وتتوقع تنفيذ 6 طروحات جديدة خلال 2027
  https://arabic.pressbee.net/show11163469.html?title=إي-إف-جي-هيرميس-تقود-انتعاشة-الطروحات-في-مصر-بمليار-دولار-وتتوقع-
- Sat 05 Dec | شبكة تواصل الإخبارية | «إي إف جي هيرميس» تنفذ 4 طروحات بقيمة مليار دولار في 2026
  https://twaslnews1.twaslnews.com/8888049/
- Sat 05 Dec | الاقتصادي نيوز | هيرميس تعيد رسم خريطة الطروحات في مصر.. 6 صفقات جديدة على الرادار خلال 2027
  https://eleqtisadenews.com/هيرميس-تعيد-رسم-خريطة-الطروحات-في-مصر-6/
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
- Mon 07 Dec | شبكة تواصل الإخبارية | أرباح كليوباترا تتراجع 22.8% رغم نمو الإيرادات 31.6%.. والحديد والصلب تقفز 159.5%
  https://twaslnews1.twaslnews.com/9024311/
  (page: did not load (403))
- Mon 07 Dec | الجريدة العقارية | 647.80 مليون جنيه.. تراجع صافي أرباح مستشفى كليوباترا خلال أول 9 أشهر في 2026
  https://www.aleqaria.com.eg/post/details/361016/مستشفى-كليوباترا
- Mon 07 Dec | عالم المال | مستشفى كليوباترا تسجل 647.8 مليون جنيه أرباحًا مجمعة خلال 9 أشهر
  https://alamalmal.net/article/945134/مستشفى-كليوباترا-تسجل-647-8-مليون-جنيه
- Mon 07 Dec | Pioneers Misr | أرباح «مستشفى كليوباترا» المجمعة تتراجع 22.78% في 9 أشهر
  https://pioneersmisr.com/125186/
- Mon 07 Dec | جريدة البورصة | أرباح "كليوباترا" تتراجع 22% إلى 647.7 مليون جنيه خلال 9 أشهر
  https://alborsaanews.com/2026/12/07/2011757
## JUFO  (3 leads)
- Tue 08 Dec | آراب فاينانس | سعر سهم جهينة للصناعات الغذائية (JUFO) اليوم
  https://www.arabfinance.com/ar/home/companyprofile/jufo
  (page: only 15 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Mon 07 Dec | جريدة الدستور | تهديد وابتزاز عبر السوشيال ميديا.. السجن 10 سنوات لعامل في جهينة
  https://www.dostor.org/5805051
  (page: did not load (403))
- Mon 07 Dec | اليوم السابع | مصرع طالب في حادث بدار السلام وإصابة شاب في انقلاب موتوسيكل بجهينة
  https://www.youm7.com/story/2026/12/7/مصرع-طالب-في-حادث-بدار-السلام-وإصابة-شاب-في-انقلاب/7646152
  > شهدت محافظة سوهاج حادثين منفصلين على طريقين بمركزي دار السلام وجهينة، أسفر الأول عن مصرع طالب يبلغ من العمر 17 سنة، بينما أسفر الحادث الثاني عن إصابة شاب يبلغ من العمر 30 سنة، إثر ادعاء انقلاب دراجة نارية، وتم نقل الجثمان إلى مشرحة دار السلام والمصاب إلى مستشفى جهينة. مصرع طالب بطريق الشيخ جامع
## MFPC  (8 leads)
- Mon 07 Dec | عالم المال | بحوث برايم: اختلاف معادلات تسعير الغاز يثير تساؤلات حول اندماج موبكو وأبو قير للأسمدة
  https://alamalmal.net/article/945191/بحوث-برايم-اختلاف-معادلات-تسعير-الغاز-يثير
  > تتجه الأنظار إلى التداعيات الاقتصادية والتشغيلية المحتملة لاندماج شركتي مصر لإنتاج الأسمدة «موبكو» وأبو قير للأسمدة، في ظل تساؤلات بشأن انعكاس اختلاف معادلات تسعير الغاز الطبيعي بين الشركتين على هيكل تكاليف الكيان الجديد، ومدى قدرته على الحفاظ على تنافسيته في الأسواق العالمية.
- Mon 07 Dec | Mubasher | مباشر | هاني جنينة: دمج "موبكو" و"أبوقير للأسمدة" قد يخفض تكلفة دعم الصناعة
  https://www.mubasher.info/news/21591578/هاني-جنينة-دمج-موبكو-و-أبوقير-للأسمدة-قد-يخفض-تكلفة-دعم-الصناعة
  > القاهرة - مباشر: قال رئيس قطاع البحوث في شركة "الأهلي فاروس"، هاني جنينة، إن دمج شركتي "موبكو" و"أبوقير للأسمدة" قد يسهم في خفض تكلفة دعم صناعة الأسمدة على الموازنة المصرية.
- Mon 07 Dec | CNBC عربية | أبوقير تحت مظلة موبكو.. والغاز بحسم ملامح الصفقة منتصف 2027
  https://www.cnbcarabia.com/161008/2026/07/12/أبوقير-تحت-مظلة-موبكو..-والغاز-بحسم-ملامح-الصفقة-منتصف-2027
  (page: only 5 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## EAST  (1 leads)
- Tue 08 Dec | بوابة بلوم | الشرقية للدخان تتلقى عرضًا إماراتيًا لتطوير أرض المقر القديم بالجيزة
  https://bloom-gate.com/النشرة-العقارية/الشرقية-للدخان-تتلقى-عرضًا-إماراتيًا/
  > الشرقية إيسترن تتلقى عرضًا إماراتيًا لتطوير أرض المقر القديم بالجيزة
## EFIH  (1 leads)
- Sat 05 Dec | الأسبوع | مصر تعرض خبراتها في «إي فاينانس» على ليبيا لتعزيز التحول الرقمي والخدمات المالية
  https://www.elaosboa.com/3043723/
  > مصر تعرض خبراتها في «إي فاينانس» على ليبيا لتعزيز التحول الرقمي والخدمات المالية أكد أحمد كجوك، وزير المالية، استعداد مصر لنقل تجربتها في رقمنة وحوكمة إدارة المالية العامة وتطوير أداء السياسة المالية إلى ليبيا، في إطار تعزيز التعاون المشترك وتبادل الخبرات بين البلدين في المجالات المالية والاقتصادية.
## EMFD  (1 leads)
- Sun 06 Dec | FilFan | نيكول سابا تغني بالنظارة لـ"إعمار مصر"
  https://www.filfan.com/galleries/17385
  (page: only 16 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## BQDC  (8 leads)
- Mon 07 Dec | بنكي | بنك القاهرة يهنئ نور الشربيني بعد تتويجها ببطولة هونج كونج للإسكواش 2026
  https://www.bankygate.com/203693
  > هنأ بنك القاهرة البطلة المصرية نور الشربيني، بمناسبة تتويجها بلقب بطولة Milwaukee Hong Kong Squash Open 2026، بعد تحقيق إنجاز جديد يضاف إلى سجلها الحافل بالبطولات والنجاحات في رياضة الإسكواش.
- Mon 07 Dec | التعمير | بنك القاهرة يهنئ نور الشربيني بتتويجها بلقب بطولة هونج كونج المفتوحة للإسكواش 2026
  https://eltaameer.com/archives/489299
  > قدم بنك القاهرة التهنئة إلى البطلة المصرية نور الشربيني، بمناسبة تتويجها بلقب بطولة Milwaukee Hong Kong Squash Open 2026 للإسكواش، في إنجاز رياضي جديد يضاف إلى مسيرتها الحافلة بالبطولات والنجاحات.
- Mon 07 Dec | بنكي | وظائف خالية ببنك القاهرة .. التفاصيل ورابط التقديم
  https://www.bankygate.com/203682
  > أعلن بنك القاهرة عن توافر فرصتي عمل جديدتين في القطاع المصرفي، في مجالي الالتزام الرقابي وإدارة المشروعات، وذلك ضمن الوظائف التي تستهدف أصحاب الخبرات المصرفية والإدارية. وتشمل الوظائف المتاحة وظيفة مسؤول أول الالتزام الرقابي (Senior Regulatory Compliance Officer)، إلى جانب وظيفة مدير مشروعات (Project Manager / Senior Project Manager).
## EGAL  (1 leads)
- Mon 07 Dec | آراب فاينانس | مصر للألومنيوم توضح حقيقة طرح حصة إضافية في البورصة
  https://www.arabfinance.com/ar/news/18481
  (page: only 12 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## AMOC  (2 leads)
- Mon 07 Dec | عالم الطاقة | أموك تشارك مؤتمر المواد ببحث علمي حول استرجاع المعادن وخفض البصمة الكربونية بالصناعات البترولية
  https://www.alamaltaqa.com/52401
  > أموك تشارك مؤتمر المواد ببحث علمي حول استرجاع المعادن وخفض البصمة الكربونية بالصناعات البترولية في إطار حرصها على دعم البحث العلمي وتطبيق مفاهيم الاستدامة في الصناعة البترولية شاركت شركة الإسكندرية للزيوت المعدنية «أموك» في فعاليات المؤتمر العربي الدولي السادس والعشرين لعلوم المواد والذي استضافته جامعة الإسكندرية خلال الفترة من 6 إلى 8 ديسمبر 2026.
- Mon 07 Dec | المستقبل اليوم | أموك تطرح رؤيتها لاسترجاع المعادن من المحفزات المستهلكة وخفض البصمة الكربونية
  https://www.elmostqpalelyuom.com/39320
  > أموك تطرح رؤيتها لاسترجاع المعادن من المحفزات المستهلكة وخفض البصمة الكربونية شاركت شركة الإسكندرية للزيوت المعدنية «أموك» في المؤتمر العربي الدولي السادس والعشرين لعلوم المواد، ببحث يناقش استرجاع المعادن من العوامل الحفازة المستهلكة، ودور هذه العملية في تحسين كفاءة استخدام الموارد وخفض البصمات الكربونية والمادية والمائية للصناعات البترولية.
## EFID  (8 leads)
- Tue 08 Dec | أصول مصر | بعد 9 سنوات من الشراكة.. «إيديتا» ترفع حصتها بالمغرب إلى 99%
  https://www.osoulmisrmagazine.com/454368
  > بعد 9 سنوات من الشراكة.. «إيديتا» ترفع حصتها بالمغرب إلى 99% عززت شركة إيديتا للصناعات الغذائية استثماراتها في السوق المغربية، بعدما استحوذت من خلال إحدى شركاتها التابعة على حصة مجموعة «ديسلوج» المغربية في شركة إيديتا للصناعات الغذائية المغرب، والبالغة 20.35%، لترتفع ملكية المجموعة في الشركة التابعة إلى 99.02%. شراكة بدأت في 2017
- Mon 07 Dec | Attasiaa | إيديتا للصناعات الغذائية تستحوذ على حصة ديسلوغ وترفع ملكيتها في فرعها المغربي إلى 99.02%
  https://www.attasiaa.com/إيديتا-للصناعات-الغذائية/
  > عززت مجموعة إيديتا للصناعات الغذائية المصرية حضورها الاستثماري بالمغرب، بعدما استحوذت، عبر إحدى الشركات التابعة لها، على حصة مجموعة «ديسلوغ» المغربية في شركة «إيديتا للصناعات الغذائية المغرب»، والبالغة 20.35 في المائة، لترفع بذلك نسبة مساهمتها في رأسمال فرعها بالمملكة إلى 99.02 في المائة.
- Mon 07 Dec | 24saa.com | "إيديتا" المصرية تستحوذ على حصة "ديسلوغ" في فرعها المغربي
  https://24saa.com/إيديتا-المصرية-تستحوذ-على-حصة-ديسلوغ/
  > 24 ساعة – متابعة أنهت مجموعة “ديسلوغ” المغربية شراكتها في شركة “إيديتا للصناعات الغذائية المغرب” عقب تفويت حصتها البالغة 20.35 في المائة إلى شركة تابعة للمجموعة المصرية “إيديتا”، لترفع هذه الأخيرة نسبة مساهمتها في فرعها المغربي إلى 99.02 في المائة.
## AAPL  (8 leads)
- Tue 08 Dec | Yahoo Finance | ‘Big Short’ Investor Steve Eisman Won’t Sell ‘Very Expensive’ Apple Stock — Weighs Musk’s ‘Telepocalypse’ And Meta’s Soaring Costs
  https://finance.yahoo.com/markets/stocks/articles/big-short-investor-steve-eisman-033438858.html
  > - Moffett estimated SpaceX could need $1 trillion across its projects and that its wireless investment could take 20 years to pay off. - Google Search revenue growth slowed from 19% to 12%, but Nathanson sees more valuable ad clicks from shoppers using AI.
- Tue 08 Dec | MarketWatch | How Apple’s stock earned the title of ‘super’ staple within your portfolio, according to an analyst
  https://www.marketwatch.com/story/how-apples-stock-earned-the-title-of-super-staple-within-your-portfolio-according-to-an-analyst-2c027125
  (page: did not load (401))
- Mon 07 Dec | Benzinga | Elon Musk's Brother Cashed Out His Last $375,000 in Apple Stock for Tesla While the Bank Threatened to Ta
  https://www.benzinga.com/news/26/12/63939632/elon-musks-brother-cashed-out-his-last-375000-in-apple-stock-for-tesla-while-the-bank-threatened-to-take-both-houses
  (page: did not load (403))
## MSFT  (8 leads)
- Tue 08 Dec | marketscreener.com | Amazon and Microsoft have six months to comply with EU rules, EU regulators say
  https://www.marketscreener.com/news/amazon-and-microsoft-have-six-months-to-comply-with-eu-rules-eu-regulators-say-ce7851d3d08dff22
  (page: did not load (403))
- Tue 08 Dec | ad-hoc-news.de | Microsoft Faces Twin Reckoning: Shareholder Human-Rights Votes and an Exploited Outlook Flaw
  https://www.ad-hoc-news.de/boerse/news/unternehmensnachrichten/microsoft-faces-twin-reckoning-shareholder-human-rights-votes-and-an-exploited-outlook-flaw/70656475
  > Microsoft shareholders are casting ballots today on two human-rights proposals at the company's virtual annual meeting, with one demanding an assessment of how effectively Microsoft identifies and manages human-rights risks when deploying its technology, and the other calling for dedicated reporting on the human-rights hazards tied to its data centers.
- Tue 08 Dec | Benzinga | OpenAI, Microsoft, Nvidia, Notion Backs Portable Context for AI Agents - Microsoft (NASDAQ:MSFT)
  https://www.benzinga.com/markets/tech/26/12/63941818/openai-microsoft-nvidia-notion-portable-ai-context-agent-standards-letter
  (page: did not load (403))
## NVDA  (8 leads)
- Tue 08 Dec | LancasterOnline | Asian stocks advance after Nvidia and other AI stocks drag Wall St lower
  https://lancasteronline.com/business/stock_market/asian-stocks-advance-after-nvidia-and-other-ai-stocks-drag-wall-st-lower/article_8c170a0e-435d-5b1f-bcc3-9ad098cfe26b.html
  > HONG KONG (AP) — Asian shares were mostly higher Tuesday after selling of Nvidia and other artificial intelligence stocks dragged Wall Street benchmarks lower. futures climbed and oil prices fell. The Nikkei 225 in Tokyo picked up 0.7% to 60,012.33. Shares in semiconductor maker Kioxia lost 2%, while other chip-related stocks rose.
- Tue 08 Dec | The Globe and Mail | Where Will Nvidia Stock Be in 5 Years?
  https://www.theglobeandmail.com/investing/markets/markets-news/motley/9179794/where-will-nvidia-stock-be-in-5-years/
  > - Nvidia's third-quarter revenue reached $115.8 billion, and management expects around $130 billion in the fourth quarter. - Vera Rubin, Nvidia's new AI platform, combines six chips, and the company says it can sharply lower the cost of running AI models.
- Tue 08 Dec | BigGo Finance | Jensen Huang Moves $26 Billion of Nvidia Stock Into Six LLCs; New York Times Estimates $8 Billion in Estate Tax Savings
  https://finance.biggo.com/news/ef57e57c-9ae1-49a2-94de-94c673a834b6
  > Jensen Huang Moves $26 Billion of Nvidia Stock Into Six LLCs; New York Times Estimates $8 Billion in Estate Tax Savings Nvidia CEO Jensen Huang's wealth-planning methods are back in the spotlight.
- Tue 08 Dec | Yahoo Finance | Nvidia 10-Q Delay: Some Board Members Reportedly Seek More Time Ahead Of Wednesday Deadline Amid Investor Lawsuit
  https://finance.yahoo.com/markets/stocks/articles/nvidia-10-q-delay-board-052603867.html
  > Nvidia 10-Q Delay: Some Board Members Reportedly Seek More Time Ahead Of Wednesday Deadline Amid Investor Lawsuit - Some Nvidia board members believe the AI chipmaker should not rush to file its 10-Q by the Wednesday deadline, according to a Semafor report.
- Tue 08 Dec | Yahoo Finance | Asian stocks are mixed after Nvidia and other AI stocks drag Wall St lower
  https://finance.yahoo.com/markets/world-indices/articles/asian-stocks-mixed-nvidia-other-051009080.html
- Tue 08 Dec | Yahoo Finance | Nvidia Board Sued Over Jensen Huang’s Return as Investor Says CEO’s ‘Word Is Now in Question’
  https://finance.yahoo.com/markets/stocks/articles/nvidia-board-sued-over-jensen-045109515.html
- Tue 08 Dec | Yahoo Finance | Prediction: Dec. 9 Will Be a Huge Day for Nvidia Investors
  https://finance.yahoo.com/markets/stocks/articles/prediction-dec-9-huge-day-043502855.html
- Tue 08 Dec | qz.com | Nvidia CEO Jensen Huang moves $26 billion in stock into 6 companies
  https://qz.com/jensen-huang-nvidia-stock-six-companies-estate-tax-120726
## AMZN  (8 leads)
- Tue 08 Dec | CryptoRank | Here is Why TD Cowen Raised Amazon Stock Price Target for 12 Months
  https://cryptorank.io/news/feed/f81bd-here-is-why-td-cowen-raised-amazon-stock-price-target-for-12-months
  (page: did not load (403))
- Tue 08 Dec | Coinpaper | Post Recalls 22 Cereals Sold at Walmart, Aldi and Amazon, Stock Falls
  https://coinpaper.com/40057/post-recalls-22-cereals-sold-at-walmart-aldi-and-amazon-stock-falls
  > - Post Consumer Brands recalled 22 cereal products nationwide over choking hazards - The recall affected products sold at major retailers, including Walmart, Aldi and Amazon - Post Holdings shares fell 2.15% to $79.80 on Monday Post Consumer Brands issued a nationwide recall of 22 cereal products after reports of choking and dental injuries.
- Tue 08 Dec | www.equiti.com | Anthropic IPO: Impact on Amazon, Google & Nvidia Stocks
  https://www.equiti.com/uae-en/news/stock-market/anthropic-ipo-impact-on-amazon-google--nvidia-stocks/
  (page: did not load (403))
## GOOGL  (8 leads)
- Tue 08 Dec | GlobeNewswire | ROSEN, A LEADING NATIONAL FIRM, Encourages Alphabet Inc.
  https://www.globenewswire.com/news-release/2026/12/08/3416897/673/en/rosen-a-leading-national-firm-encourages-alphabet-inc-investors-to-secure-counsel-in-securities-class-action-googl-goog-googm-googn.html
  (page: did not load (403))
- Mon 07 Dec | TIKR.com | Waymo’s Sensor Stack Is “an Albatross,” Says Top VC Steve Jurvetson. That’s a Warning for Alphabet
  https://www.tikr.com/blog/waymos-sensor-stack-is-an-albatross-says-top-vc-steve-jurvetson-thats-a-warning-for-alphabet
  > - Future Ventures co-founder Steve Jurvetson said on 20VC that Waymo’s sensor stack is “an albatross,” as Waymo reportedly weighs a share sale at about $140 billion. - If he’s right, Alphabet pays for that cost through Waymo’s losses as the fleet grows.
- Mon 07 Dec | Investor's Business Daily | Alphabet (GOOGL) Stock Quotes, Company News And Chart Analysis
  https://www.investors.com/news/technology/alphabet-googl-stock-quotes-company-news-google-stock-chart-analysis/
  > Google Stock Quote | Alphabet Ratings Are These Magnificent Seven Stocks A Buy Now?
## META  (8 leads)
- Tue 08 Dec | GuruFocus | WhatsApp Adds Optional Scam Alert Feature; Meta (META) Stock Trades Below GF Value™
  https://www.gurufocus.com/news/9244239/whatsapp-adds-optional-scam-alert-feature-meta-meta-stock-trades-below-gf-value
  (page: did not load (403))
- Tue 08 Dec | Yahoo! Finance Canada | META Dec 2026 502.500 put (META261209P00502500) Stock Price, News, Quote & History
  https://ca.finance.yahoo.com/quote/META261209P00502500/
  (page: did not load (404))
- Tue 08 Dec | Gotrade | Meta Stock Rises 4.0% on EU Launch of Muse Agent (Dec 7)
  https://www.heygotrade.com/en/news/meta-meta-stock-news-december-8-2026/
  > - Financial media tied the gain to Meta's launch of its Muse AI agent across the European Union that day. - Meta finished 5.55 percentage points ahead of QQQ (Nasdaq-100 ETF), which fell 1.57%.
- Tue 08 Dec | TipRanks | SpaceX, AMD and Meta: Cathie Wood Buys $15.7M of Two Stocks, Sells $8.3M of the Third
  https://www.tipranks.com/news/article/spacex-amd-and-meta-cathie-wood-buys-15-7m-of-two-stocks-sells-8-3m-of-the-third
  (page: did not load (403))
- Tue 08 Dec | www.tokenpost.com | Ark Invest Sells 12,771 Meta Platforms Shares for About $8.3M
  https://www.tokenpost.com/news/insights/70863
- Tue 08 Dec | Benzinga | SPCX, AGXI, META, TOL, TSLA: 5 Trending Stocks Today - Tesla (NASDAQ:TSLA)
  https://www.benzinga.com/markets/equities/26/12/63940865/spacex-ace-green-holdings-meta-platforms-toll-brothers-and-tesla-why-these-5-stocks-are-on-investors-radar-today
- Tue 08 Dec | TradingView | SpaceX, Ace Green Holdings, Meta Platforms, Toll Brothers and Tesla: Why These 5 Stocks Are on Investors' Radar Today
  https://www.tradingview.com/news/benzinga:9df94cc29094b:0-spacex-ace-green-holdings-meta-platforms-toll-brothers-and-tesla-why-these-5-stocks-are-on-investors-radar-today/
- Tue 08 Dec | BigGo Finance | Meta Stock Rally Lifts Zuckerberg Back to No. 4 on Billionaire Ranking, Wealth Up $7.5 Billion
  https://finance.biggo.com/news/ec230f25-aad2-4d0c-8784-55479f808707
## TSLA  (8 leads)
- Tue 08 Dec | TradingView | TSLA: Tesla Stock Plunges 10% as Blockbuster $3.5 Trillion SpaceX Merger Talks Collapse
  https://www.tradingview.com/news/tradingview:cb6e780ea094b:0-tsla-tesla-stock-plunges-10-as-blockbuster-3-5-trillion-spacex-merger-talks-collapse/
  > TSLA: Tesla Stock Plunges 10% as Blockbuster $3.5 Trillion SpaceX Merger Talks Collapse - Tesla stock plunges more than 10% Tesla investors are now left to reassess the company's prospects as a standalone business. 💔 A $3.5 trillion marriage that wasn't meant to be
- Tue 08 Dec | BeInCrypto | Why the Tesla-SpaceX Merger Failed and What Comes Next for Both
  https://beincrypto.com/why-tesla-spacex-merger-failed/
  (page: did not load (403))
- Tue 08 Dec | AI: Reset to Zero | AI: SpaceX + Tesla, ‘No Cigar’. Now Piece by Piece? AI-RTZ #1294
  https://michaelparekh.substack.com/p/ai-spacex-tesla-no-cigar-now-piece
  (page: did not load (403))
- Tue 08 Dec | Morning Brew | SpaceX and Tesla won’t be merging after all
  https://www.morningbrew.com/stories/spacex-and-tesla-will-not-be-merging-after-all
  > Elon Musk’s two biggest companies won’t be joining forces. The potential merger between rocket outfit SpaceX and automobile maker Tesla was called off yesterday when negotiating teams could not come to terms on a deal that would have bolstered Musk’s foothold in AI.
- Tue 08 Dec | Yahoo Finance | TSLA Stock Turns Green Overnight: Tesla’s Price Tag Reportedly Stalled SpaceX Merger — ARK Sees Talks Resuming After Earnings
  https://finance.yahoo.com/markets/stocks/articles/tsla-stock-turns-green-overnight-043650810.html
- Tue 08 Dec | Coinpedia | SpaceX And Tesla Merger Talks Reportedly Collapse, Tesla Stock Falls
  https://coinpedia.org/crypto-live-news/spacex-and-tesla-merger-talks-reportedly-collapse-tesla-stock-falls/
- Tue 08 Dec | Drive | Major blow for Elon Musk as Tesla talks scrapped
  https://www.drive.com.au/news/tesla-stock-takes-a-hit-as-5-trillion-merger-proposal-scrapped/
- Tue 08 Dec | Yahoo Finance | Tesla (TSLA) Shares Just Hit a Speed Bump. Here’s What Went Wrong
  https://finance.yahoo.com/markets/stocks/articles/tesla-tsla-shares-just-hit-034109640.html
## JPM  (8 leads)
- Tue 08 Dec | Bloomberg.com | JPMorgan Slashes Korean Stock Target by 42% as AI Trade Stutters
  https://www.bloomberg.com/news/articles/2026-12-08/jpmorgan-slashes-kospi-korean-stock-target-ai-trade-stutters
  (page: did not load (403))
- Tue 08 Dec | Taiwan News | JPMorgan to cover NT$19.8 million loss from Taiwan stock trading error
  https://www.taiwannews.com.tw/en/news/6486073
  (page: did not load (403))
- Tue 08 Dec | 매일경제 | JPMorgan Chase: “Global M&A Market Was Biggest This Year Since 2021”
  https://www.mk.co.kr/en/stock/12228860
  > Despite headwinds including conflict in the Middle East, oil-driven inflation and persistently high interest rates, the global mergers and acquisitions (M&A) market recorded its second-largest total ever this year. An analysis attributed the growth to megadeals by large companies seeking to expand and investment in artificial intelligence (AI).
## XOM  (8 leads)
- Tue 08 Dec | Investify | ExxonMobil to divest from Indonesia's Cepu oil and gas block, upstream regulator says
  https://www.investify.pk/news/100000164344/exxonmobil-to-divest-from-indonesia-s-cepu-oil-and-gas-block-upstream-regulator-says
  > ExxonMobil to divest from Indonesia's Cepu oil and gas block, upstream regulator says Business Recorder • • 1 min read ExxonMobil plans to exit its interest in Indonesia’s Cepu oil and gas block, upstream regulator chief Djoko Siswanto said on Tuesday, according to Business Recorder.
- Tue 08 Dec | The Australian | Stonepeak linked to ExxonMobil NZ sale: DataRoom
  https://www.theaustralian.com.au/business/dataroom/stonepeak-linked-to-exxonmobil-nz-sale/news-story/ce9fbc7a6f5e1085db98a89a12177d30
  (page: did not load (403))
- Tue 08 Dec | BW Auto World | ExxonMobil Starts Operations At Rs 900 Crore Lubricants Plant In Maharashtra
  https://bwautoworld.com/article/exxonmobil-starts-operations-at-rs-900-crore-lubricants-plant-in-maharashtra-637177
  > ExxonMobil has commenced operations at its first lubricant manufacturing plant in India, located in the Maharashtra Industrial Development Corporation's (MIDC) Isambe Industrial Area in Raigad, Maharashtra. Announced in 2023 with an investment of nearly Rs 900 crore (US$110 million), the facility has an annual production capacity of 1,59,000 kilolitres of finished lubricants.
## AVGO  (8 leads)
- Tue 08 Dec | FXLeaders | Broadcom Earnings Preview: AVGO Stock Tests $300 Support as the OpenAI Revenue Worries Weigh
  https://www.fxleaders.com/news/2026/12/07/broadcom-earnings-preview-avgo-stock-tests-300-support-as-the-openai-revenue-worries-weigh/
  > Broadcom Earnings Preview: AVGO Stock Tests $300 Support as the OpenAI Revenue Worries Weigh Broadcom (AVGO) stock has reversed towards $300 ahead of this week's fiscal fourth-quarter earnings, as concerns about slowing OpenAI revenue growth trigger an 8% selloff, overshadowing potential Google TPU orders, expanding custom-chip projects and renewed analyst optimism.
- Tue 08 Dec | Gotrade | Broadcom Stock (AVGO) Falls 2.2% as Chip Stocks Slide (Dec 7)
  https://www.heygotrade.com/en/news/broadcom-avgo-stock-news-december-8-2026/
  > AI-powered contentSome parts of this article are powered by AI. - Broadcom (AVGO) closed at $310.22 on December 7, 2026, down $6.96 (-2.19%), in a broad chip stock sell-off. - Financial media tied the slide to Nvidia's delayed quarterly filing and concerns over AI spending, with no company-specific news from Broadcom.
- Mon 07 Dec | AskTraders.com | Broadcom Reports Wednesday With Shares 37% Below June Peak
  https://www.asktraders.com/analysis/broadcom-reports-wednesday-with-shares-37-below-june-peak/
  > Broadcom (NASDAQ: AVGO), the maker of custom AI chips, networking chips and VMware software, reports fiscal fourth-quarter results on Wednesday after the US close, with its call at 10pm UK time. The shares ended today’s session at $310.22, down 2.2% from Friday’s close of $317.18.
- Mon 07 Dec | MarketBeat | Broadcom (NASDAQ:AVGO) Stock Price Down 2.2% - Time to Sell?
  https://www.marketbeat.com/instant-alerts/price-broadcom-nasdaq-avgo-stock-price-down-22-time-to-sell-2026-12-07/
  > Broadcom (NASDAQ:AVGO) Stock Price Down 2.2% - Time to Sell? - Broadcom shares fell 2.2% in Monday trading, closing at $310.22 after reaching an intraday low of $300.75; trading volume was 13% below its average.
- Mon 07 Dec | Yahoo Finance | Not Nvidia. Not Broadcom. This Is the Artificial Intelligence (AI) Chip Stock Wall Street Is Underestimating for 2027.
  https://finance.yahoo.com/technology/ai/articles/not-nvidia-not-broadcom-artificial-222002792.html
- Mon 07 Dec | Seeking Alpha | Broadcom: A Good Man In The Storm (NASDAQ:AVGO)
  https://seekingalpha.com/article/4975568-broadcom-a-good-man-in-the-storm
- Mon 07 Dec | Howl.Link | 7 Stocks Priced For Bigger Earnings Swings Than Broadcom And Costco
  https://t.co/UgB5hSEmAx
- Mon 07 Dec | TradingView | Broadcom Inc expected to post earnings of $3.81 a share - Earnings Preview
  https://www.tradingview.com/news/reuters.com,2026:newsml_L8N47I209:0-broadcom-inc-expected-to-post-earnings-of-3-81-a-share-earnings-preview/
## BRK.B  (8 leads)
- Tue 08 Dec | Turks and Caicos Weekly News | Where will Warren Buffett's billions go?
  https://tcweeklynews.com/where-will-warren-buffetts-billions-go-p16574-155.htm
  > Where will Warren Buffett's billions go? Warren Buffett has died at the age of 96, leaving behind an estimated fortune of $157bn (£120bn). But the Berkshire Hathaway founder's three children are set to inherit less than 1% of that amount.
- Tue 08 Dec | Investing.com | Warren Buffett’s Greatest Investment: Patience
  https://www.investing.com/analysis/warren-buffetts-greatest-investment-patience-200693084
  > 89% of Buffett’s fortune came after age 66, the age when many people retire. His investment journey shows the patience required to build wealth over time, even through major market downturns. Warren Buffett has spent 96 years demonstrating it. Since 1964, Buffett’s Berkshire Hathaway (NYSE:BRKb) has gained 6,099,294%, compared with +46,061% for the S&P 500.
- Tue 08 Dec | Morningstar | Dividends Incoming? How Greg Abel Could Break From Warren Buffett’s Berkshire Playbook
  https://global.morningstar.com/en-nd/stocks/dividends-incoming-how-greg-abel-could-break-warren-buffetts-berkshire-playbook
  (page: only 0 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## WMT  (8 leads)
- Tue 08 Dec | Coinpaper | Post Recalls 22 Cereals Sold at Walmart, Aldi and Amazon, Stock Falls
  https://coinpaper.com/40057/post-recalls-22-cereals-sold-at-walmart-aldi-and-amazon-stock-falls
  > - Post Consumer Brands recalled 22 cereal products nationwide over choking hazards - The recall affected products sold at major retailers, including Walmart, Aldi and Amazon - Post Holdings shares fell 2.15% to $79.80 on Monday Post Consumer Brands issued a nationwide recall of 22 cereal products after reports of choking and dental injuries.
- Tue 08 Dec | Mashable | Walmart has the Jackery Explorer 1000 both in stock and on sale for $469
  https://mashable.com/tech/dec-7-jackery-explorer-1000-deal
  > SAVE $130: The Jackery Explorer 1000 portable power station is on sale at Walmart for $469, down from the list price of $599. That's a 22% discount. But as luck would have it, Walmart is here to save the day.
- Mon 07 Dec | Chrome Unboxed | Walmart’s Onn 4K Pro is back in stock and still worth every penny at $70
  https://chromeunboxed.com/walmarts-onn-4k-pro-is-back-in-stock-and-still-worth-every-penny-at-70/
  > Support our independent tech coverage. Chrome Unboxed is written by real people, for real people—not search algorithms. Join Chrome Unboxed Plus for just $2 a month to get an ad-free experience, access to our private Discord, and more.
## V  (8 leads)
- Tue 08 Dec | Business Standard | Secured business loans overtake student lending amid US visa curbs: InCred
  https://www.business-standard.com/companies/start-ups/secured-business-loans-overtake-student-lending-amid-us-visa-curbs-incred-126120800392_1.html
  (page: did not load (403))
- Tue 08 Dec | Business Standard | Golden visa no more? Europe is closing route to Schengen through investment
  https://www.business-standard.com/immigration/golden-visa-no-more-europe-is-closing-route-to-schengen-through-investment-126120800266_1.html
  (page: did not load (403))
- Tue 08 Dec | Quantisnow | Card networks keep getting new ratings, and Visa keeps getting new revenue
  https://www.quantisnow.com/desk/tariq-rahman/tariq-card-networks-keep-getting-new-ratings-and-visa-keeps-2026-12-07
  (page: did not load (403))
## ORCL  (8 leads)
- Tue 08 Dec | FinanceFeeds | Oracle Stock $94.80: Q2 Results Date Set for 14 December
  https://financefeeds.com/oracle-orcl-stock-95-tuesday-q2-results-set-for-december-14-bull-108-bear-86/
  > - Latest close: $94.80 on Monday 7 December, down $2.72 or 2.79 percent from Friday’s $97.52; range $92.27-$95.08 on about 38.9 million shares (Yahoo Finance). - New low: Monday’s $92.27 intraday low is the bottom of Oracle’s 52-week range, which runs up to $250.25 (Yahoo Finance).
- Tue 08 Dec | MEXC | Oracle Stock Technical Analysis: ORCL Support, Resistance, Trend Signals and Long-Term Outlook
  https://www.mexc.com/crypto-pulse/article/oracle-stock-technical-analysis-198717
  (page: did not load (403))
- Tue 08 Dec | ad-hoc-news.de | Oracle's Credit Insurance Hits Record High as Wall Street Recalibrates Its AI Bet
  https://www.ad-hoc-news.de/boerse/news/unternehmensnachrichten/oracle-s-credit-insurance-hits-record-high-as-wall-street-recalibrates-its-ai-bet/70656511
  > The cost of insuring Oracle's debt against default climbed to an all-time high on Friday, with five-year credit default swaps widening by 21.27 basis points to 384.87 basis points, according to Markit.
- Tue 08 Dec | ad-hoc-news.de | Oracle Slips as Cantor Trims Target, Keeping Bullish Rating Ahead of December 14 Results
  https://www.ad-hoc-news.de/boerse/news/unternehmensnachrichten/oracle-slips-as-cantor-trims-target-keeping-bullish-rating-ahead-of-december-14-results/70656321
  > Oracle shares fell 3.1% on Tradegate on Monday, closing at €87.20, as concerns about the profitability of AI infrastructure spending weighed on the broader market. Cantor Fitzgerald cut its price target on the stock from $284 to $207 while maintaining an "Overweight" rating, citing a reassessment of the company's valuation.
- Tue 08 Dec | TIKR.com | Oracle Stock Is Down 55% in a Year, Pushing Its Dividend Yield to 2%
  https://www.tikr.com/blog/oracle-stock-is-down-55-in-a-year-pushing-its-dividend-yield-to-2
- Mon 07 Dec | Seeking Alpha | Oracle: No End In Sight For The OpenAI Overhang (NYSE:ORCL)
  https://seekingalpha.com/article/4975586-oracle-no-end-in-sight-for-the-openai-overhang
- Mon 07 Dec | MarketBeat | Oracle (NYSE:ORCL) Stock Falls 2.7% on Analyst Downgrade
  https://www.marketbeat.com/instant-alerts/price-oracle-nyse-orcl-stock-falls-27-on-analyst-downgrade-2026-12-07/
- Mon 07 Dec | Coinpaper | Oracle Stock Hits Three-Year Low as AI Infrastructure Financing Costs Surge
  https://coinpaper.com/40046/oracle-stock-hits-three-year-low-as-ai-infrastructure-financing-costs-surge
## COST  (8 leads)
- Tue 08 Dec | Investing.com Canada | Form 4 Costco Wholesale Corp: John Christopher Sullivan (Executive VP) For: 4 December
  https://ca.investing.com/news/stock-market-news/form-4-costco-wholesale-corp-john-christopher-sullivan-executive-vp-for-4-december-93CH-5000861
  (page: did not load (403))
- Tue 08 Dec | JournalArta | Costco stock may be judged on margins, not sales, into Thursday’s earnings
  https://journalarta.com/en/2026/12/08/costco-stock-may-be-judged-on-margins-not-sales-into-thursdays-earnings/
  > Costco stock may be judged on margins, not sales, into Thursday’s earnings Costco (COST) gave back an early gain on Monday to close at $1,096.73, still 1.53% below its 52-week high.
- Tue 08 Dec | EatingWell | The $18 Costco Holiday Find I Wait All Year to Stock Up On
  https://www.eatingwell.com/costco-holiday-find-to-stock-up-on-12292737
  (page: did not load (403))
## NFLX  (8 leads)
- Tue 08 Dec | Moomoo | Netflix (NFLX) Stock Price, News, Quotes, Financial Reports
  https://www.moomoo.com/stock/NFLX-US?chain_id=Name1K9-3FXPhg.1lheslg&global_content={"promote_id":13764,"sub_promote_id":57,"f":"www.moomoo.com/stock/P-US"}
  (page: only 0 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Tue 08 Dec | Business Insider | NetFlix Inc (NFLX) Stock Price and Data
  https://www.businessinsider.com/markets/stocks/nflx-stock
  > Netflix's relatively simple business model involves only one business, its streaming service. It has the biggest television entertainment subscriber base in both the United States and the collective international market, with more than 325 million subscribers globally. Netflix has exposure to nearly the entire global population outside of China.
- Tue 08 Dec | Stocktwits | Netflix’s 2027 Movie Slate Is Getting Bigger – But Its CEO Sarandos Says The Real Money Is Still In TV
  https://stocktwits.com/news-articles/markets/equity/netflix-ceo-reaffirms-tv-first-strategy-even-as-it-prepares-for-narnia-charlie-vs-the-chocolate-factory-theatrical-releases/cN50IgrR9u2
  > (NFLX) is doubling down on its TV content strategy even as the streaming giant gears up for massive theatrical releases in 2027.
## INTC  (8 leads)
- Mon 07 Dec | GuruFocus | Intel Corp (INTC) Shares Fall 5.0% -- GF Value Says Still Overvalued
  https://www.gurufocus.com/news/9243095/intel-corp-intc-shares-fall-50-gf-value-says-still-overvalued
  (page: did not load (403))
- Mon 07 Dec | MarketBeat | Intel (NASDAQ:INTC) Shares Down 4.9% - Here's Why
  https://www.marketbeat.com/instant-alerts/price-intel-nasdaq-intc-shares-down-49-heres-why-2026-12-07/
  > Intel (NASDAQ:INTC) Shares Down 4.9% - Here's Why - Intel shares fell 4.9% to $55.64 in Monday trading, with volume 29% below its average. - Investor concerns include persistent PC-market weakness, inventory and manufacturing challenges, and the risks of Intel’s costly foundry expansion.
- Mon 07 Dec | Coinpaper | AI Chip Stocks: AMD Falls 5% as Nvidia, Micron, Intel and Broadcom Slide
  https://coinpaper.com/40040/ai-chip-stocks-amd-falls-5-as-nvidia-micron-intel-and-broadcom-slide
  > - AMD faces renewed scrutiny over semiconductor exports to China - Philadelphia Semiconductor Index falls approximately 5% during Monday trading AI chip stocks extended their losses on Monday, December 7, as growing concerns over semiconductor exports to China, Nvidia's financial reporting problems and weakening investor confidence pressured some of the industry's largest manufacturers.
- Mon 07 Dec | Pluang | Intel shares have fallen 62% from their June pe...
  https://pluang.com/en/news-feed/saham-intel-layak-dibeli-setelah-naik-48-persen-dan-terkoreksi
  (page: did not load (403))
- Mon 07 Dec | Nasdaq | Intel Stock Is Up 48% This Year. Is It Too Late to Buy?
  https://www.nasdaq.com/articles/intel-stock-48-year-it-too-late-buy
- Mon 07 Dec | TipRanks | Intel Stock (NASDAQ:INTC) Slides as it Beats Nvidia to the Naming Punch
  https://www.tipranks.com/news/intel-stock-nasdaqintc-slides-as-it-beats-nvidia-to-the-naming-punch
- Mon 07 Dec | TIKR.com | Intel Is the Real Loser if Huang Goes: Nvidia Still Holds 161.1 Million Intel Shares
  https://www.tikr.com/blog/intel-is-the-real-loser-if-huang-goes-nvidia-still-holds-161-1-million-intel-shares?ref=tikrblog
- Mon 07 Dec | KuCoin | Intel Shares Drop 5.79% Amid Semiconductor Sell-Off and Nvidia Scrutiny
  https://www.kucoin.com/news/flash/intel-shares-drop-5-79-amid-semiconductor-sell-off-and-nvidia-scrutiny
## LLY  (8 leads)
- Tue 08 Dec | LinkedIn | Can a blood test warn you of Alzheimer's before you forget? Eli Lilly's big bet - CNBC TV18
  https://www.linkedin.com/posts/cnbc-tv18_can-a-blood-test-warn-you-of-alzheimers-activity-7535968942163431424-0dHe
  (page: only 41 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Tue 08 Dec | medwatch.com | Eli Lilly CEO sees plenty of room to grow after record run
  https://medwatch.com/News/Pharma___Biotech/article19905187.ece
  (page read: it never names the company, so probably not about it: skip)
- Tue 08 Dec | Arise News | Eli Lilly CEO Says Global Obesity Drug Market Is Still Far From Reaching Its Potential
  https://www.arise.tv/eli-lilly-ceo-says-global-obesity-drug-market-is-still-far-from-reaching-its-potential/
  > Eli Lilly Chief Executive Officer Dave Ricks has said the global market for obesity treatments remains far from reaching its full potential, arguing that millions of people who could benefit from the medicines are still untreated.
Read 86 lead pages for you (logged in the research log); open a page only where the excerpt is not enough.
- No leads: ALCN, SKPC.
