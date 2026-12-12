# Recap notes: markets, week ahead, sports, tech and culture (Sun Dec 6 to Sat Dec 12, 2026)

Search budget 13 used (search.py 13) plus page reads of CoinGecko/Coinbase/Kraken APIs, Yahoo chart API, BoJ/BoE/ECB schedule pages. FactIQ not used.

### The week's changes table (Friday Dec 4 or Saturday Dec 5 baseline to Friday Dec 11 or Saturday Dec 12)
| Item | Baseline | Week close | Change |
|---|---|---|---|
| EGX30 (Thu close) | 50,909.9 (Thu Dec 3) | 50,725.2 (Thu Dec 10) | -0.36% |
| USD/EGP, CBE sell | 54.0063 (logged Dec 5 entry) | 54.33 (CBE sell Dec 10; 54.3257 logged) | +0.60% (pound weaker) |
| Gold 21K, EGP/g | 5,860 (Sat Dec 5 entry) | 5,940 (Sat Dec 12) | +1.37% |
| Gold, $/oz | 3,783.30 (Dec 4) | 3,745.30 (Dec 11 close, Yahoo) | -1.0% |
| Brent, $/bbl | 91.63 (Dec 4 settle) | 84.77 (Dec 11 settle) | -7.5% |
| S&P 500 | 7,297.07 (Dec 4) | 7,066.17 (Dec 11) | -3.16% |
| Nasdaq Composite | 24,186.78 | 23,587.96 | -2.48% |
| Dow Jones | 50,760.79 | 48,993.88 | -3.48% |
| Bitcoin | 45,020 (Sat Dec 5 entry) | about 47,700 (Sat Dec 12, morning) | +6.0% |
- Basis: data/markets.json entries are dated by edition and hold the prior session's close (12-11 entry = Thu Dec 10 for EGX and CBE, Dec 10 US). EGX30 compared Thursday to Thursday (EGX trades Sun-Thu; closed Fri/Sat). US/Brent Friday close to Friday close. Bitcoin is a spot snapshot, Saturday to Saturday, so not a close. Percentages my computation. Bitcoin hit about $41,000 over the weekend of Dec 5-6 (Fortune) and fell back below $47,000 Fri early (AP).
- Confirmations: S&P 7,066, Nasdaq 23,588, Dow 48,994 Dec 11 (Yahoo Finance / Motley Fool; Dow weekly -3.48% also FinanceFeeds). Brent 84.77 Dec 11 in Yahoo chart data (BZ=F), Dec 10 close 90.18; "Brent lost more than 7% for the week" EnergyNow headline (page not loaded); "fell more than 6% Friday, lowest since August" (China Labour Bulletin). Gold $3,745.30 Yahoo. Bitcoin: CoinGecko $47,748 (+2.6% 24h) at about 09:15 UTC Dec 12; Coinbase spot $47,658.65; Kraken last $47,663.80; UkrMedia News $47,588 (+1.36%) morning. CoinDesk did not load.
- Gold 21K: Marsad Al Dahab via Sada Elbalad English Friday Dec 11 evening 5,970 (24K 6,823, 18K 5,117); Thursday Dec 10 near 6,000. The Saturday 5,940 is the fetch only. Open: no Saturday second source.
- USD/EGP: mid 54.24 Dec 12 (fetch, no second source); CBE sell 54.33 Dec 10 is the latest logged central bank rate. Open: second source for 54.24 and Friday-Saturday rate.
- Best and worst EGX30 desk stocks (desk stocks only, 21 names in data/markets.json egx.*, Thu Dec 3 to Thu Dec 10 closes, EGP): best Fawry FWRY +3.35% (17.90 to 18.50), Telecom Egypt ETEL +3.29% (130.72 to 135.02), EFID +1.43% (21.00 to 21.30). Worst CLHO -9.03% (14.29 to 13.00), AMOC -4.24% (11.79 to 11.29), MFPC -3.89% (38.55 to 37.05), EMFD -3.67% (12.80 to 12.33). COMI -0.40% to 125.5. Single-source (data log); EGX30 was -0.36%.

### Wall Street's week: AI financing scare, a Fed hike, and a Friday rebound
- S&P -3.16%, Dow -3.48%, Nasdaq -2.48% on the week (Dec 4 to Dec 11 closes). Dow's lowest close since Nov 20 (FinanceFeeds); second straight weekly loss.
- Dec 4: OpenAI revenue report and Nvidia delayed filing; S&P -1.47%, Nasdaq -2.37%. Dec 7 and 8 more AI-valuation worries; Nvidia fifth straight loss Dec 8.
- Dec 9: Fed raised 25bp to 4.00%-4.25% (unanimous, first meeting under chair Kevin Warsh), signaled at least two more hikes in 2027; indexes recovered to flat after a lurch down at 2pm ET.
- Dec 10: S&P -2.91%, Dow -1,586.58 points (-3.13%), Nasdaq about -3%, after Nscale paused its roughly $45bn West Virginia data center for Anthropic citing financing difficulty. Mizuho: "The key market question has shifted from whether AI demand exists to whether project developers can fund capacity at economically sustainable returns."
- Dec 11 (Fri): S&P +0.27% to 7,066, Nasdaq +1.09% to 23,588, Dow -0.31% to 48,994 (energy weakness); 10-year yield 4.93%; semiconductors rebounded (Philadelphia semiconductor index +4%+ per Sina Finance via TradingView).
- Src: Yahoo Finance https://finance.yahoo.com/markets/stocks/articles/stock-market-today-dec-11-222517190.html ; Yahoo Finance (Dec 10) https://finance.yahoo.com/markets/stocks/articles/dow-jones-suffers-worst-day-000100207.html
- Chk: Motley Fool https://www.fool.com/coverage/stock-market-today/2026/12/11/stock-market-today-dec-11-broadcom-jumps-on-better-than-expected-fiscal-q4-results-and-raised-ai-guidance/ ; FinanceFeeds https://financefeeds.com/dow-jones-48994-saturday-week-ahead-after-3-5-percent-weekly-loss-bull-50480-bear-48150/ ; AP via Seattle PI (Dec 10 percentages) https://www.seattlepi.com/news/world/asian-shares-sink-after-inflation-report-sends-us-a22575694 ; Fed: Reuters via Kitco https://www.kitco.com/news/off-the-wire/2026-12-09/fed-unanimously-raises-rates-treasury-yields-pull-back and BBC https://www.bbc.co.uk/news/articles/cxlylp5lg25vo
- Why: AI funding doubts meet hawkish Fed.
- Open: Dec 10 index levels from fetch_figures only (Dec 10 Dow 49,148.59 implies Dec 11 -154.72, consistent). Fed dot-plot detail differs by outlet (BBC: 8 of 18 see peak 4.75%-5%; NBC and Reuters: at least two more hikes in 2027).

### Broadcom jumps almost 9% on AI guidance; Meta up on JPMorgan pick
- Broadcom +8.72% to $350.80 on Dec 11 after fiscal Q4 (reported Dec 9): revenue $35.44B vs $34.88B expected, adjusted EPS $3.91 vs $3.81, AI chip sales $22.3B (+245%), Q1 revenue guide $38.7B vs $37.2B, buyback up to $20B (theclosingprint, single source for those figures). Volume 57.1M shares.
- Meta: shares up about 5% intraday Friday ($684.60 per Around Prague, +5.43%). Reasons: JPMorgan named it among top internet picks for 2027; Muse AI app topped EU App Store charts after EU rollout (Stocktwits via TradingView). Meta's logged Dec 10 close 649.37.
- Src: Motley Fool (Broadcom, above). Meta: TradingView/Stocktwits https://www.tradingview.com/news/stocktwits:210cad428094b:0-meta-stock-jumps-as-jpmorgan-names-it-among-top-internet-picks-for-2027-muse-tops-eu-app-store-charts/
- Chk: MLQ.ai intraday (Broadcom +9.16%, Micron +7.41%, Meta +5.69%, Nvidia +2.16% at 1:52pm ET) https://mlq.ai/news/nasdaq-rises-08-after-thursdays-rout-as-chips-rebound-and-oil-sinks/ ; Broadcom results: theclosingprint https://www.theclosingprint.net/2026/12/post-market-summary-2026-12-09/
- Open: Meta Friday close % not found (intraday only); Broadcom results figures single source.

### US November CPI 3.7%, core 2.9%; prices fell 0.1% in the month
- Dec 10, BLS: headline +3.7% y/y (October 4.1%), -0.1% m/m after +0.4%; gasoline -8.6% m/m; core +0.2% m/m, +2.9% y/y; in line with forecasts. Bullard: January hike decision a "close call".
- Src: 24/7 Wall St. https://247wallst.com/investing/2026/12/10/november-cpi-inflation-sticks-at-3-7-as-the-feds-interest-rate-battle-gets-tougher/
- Chk: TradingView/Stocktwits https://www.tradingview.com/news/stocktwits:88fc61727094b:0-us-cpi-falls-in-november-as-gas-prices-tumble-bullard-says-decision-on-january-fed-rate-hike-a-close-call/ ; NBC (3.7% consensus) https://www.nbcnews.com/business/economy/federal-reserve-interest-rate-decision-rcna613372

### Brent settles at $84.77, lowest since August, as Iran risk premium fades
- Dec 11 settle $84.77, -6.0% on the day (Dec 10 $90.18); week -7.5% from $91.63 on Dec 4. WTI about $77.85 early Friday (AP). Triggers: US House voted Thursday to curb the Iran war without congressional authorization; Netanyahu ousted, Gadi Eisenkot new Israeli prime minister (HDFC Sky); Hormuz risk remains, analysts warn. IEA sees surplus in Q4 2026 (Reuters Dec 7).
- Src: Yahoo Finance chart data BZ=F https://query1.finance.yahoo.com/v8/finance/chart/BZ=F ; AP via Seattle PI (link above)
- Chk: China Labour Bulletin (Brent "more than 6%", lowest since August) https://clb.org.hk/en/business/Oil-prices-plunge-as-US-House-votes-to-curb-Iran-war-Netanya-0c705f ; HDFC Sky https://hdfcsky.com/news/brent-crude-oil-price-today-december-11-2026-brent-falls-2percent-to-88-4-as-iran-war-risk-premium-eases
- Open: earlier note said "weekly loss nearly 3%" (HDFC, intraday); the Friday settle shows -7.5% vs Dec 4. Exchange settle not read at ICE or Reuters (pages did not load).

### Global stocks: Asia and Europe sell off Friday; Gulf holds up
- Dec 11 Asia closes: Nikkei -3.8% to 57,564.61; Kospi -5.4% to 5,064.32; Taiex -5.3%; Hang Seng -0.9% to 22,227.41; ASX 200 -2.4% (AP). Europe early Friday DAX -2.4%, CAC -1.8%, FTSE -1.7% (not closes). Dec 10 Gulf closes: Saudi +0.2% to 10,146; Dubai +0.9% to 6,840; Egypt blue chip -0.4% to 50,725 (Reuters via Zawya).
- Src: AP via Seattle PI (above). Chk: Yahoo Finance UK https://uk.finance.yahoo.com/news/further-sell-off-tech-stocks-071853375.html ; Zawya https://www.zawya.com/en/capital-markets/mideast-stocks-most-gulf-bourses-close-higher-as-traders-look-past-fed-hike-2908339
- Open: European closes and weekly changes for Europe/Asia not found.

### Bitcoin back near $47,700
- Bitcoin about $47,700 Sat Dec 12 morning, up roughly 2.6% over 24 hours (CoinGecko). Earlier: dropped nearly 5% to about $46,700 Fri on Asia tech sell-off (CoinDesk headline); Chainalysis: more than $30bn left quantum-exposed addresses in about a week (MLQ.ai). CoinDesk says bitcoin is close to a record 10th straight weekly loss (headline only).
- Src: CoinGecko API https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd ; Chk: Coinbase API https://api.coinbase.com/v2/prices/BTC-USD/spot ; UkrMedia https://ukrmedia.news/en/economics/crypto-prices-december-12-bitcoin-fed/
- Open: "10th straight weekly loss" CoinDesk headline not opened; weekly percentage depends on the baseline (Dec 5 entry 45,020).

### The Week Ahead, Dec 13 to 19: central banks, Oracle, EGX short selling
- Sun Dec 13: Amr Abol-Enein becomes Sovereign Fund of Egypt CEO; deadline for Zamalek and Pyramids to request foreign referees for Dec 28 match (Youm7).
- Mon Dec 14: Oracle results (expected, TradingView; Oracle closed $96.87 Dec 11 log entry, date not confirmed by the company); Meta ex-dividend $0.525 (paid Dec 22); Al Ahly v Petrol Asyut 8pm and Zamalek v Smouha (calendar_facts draft; times not re-verified); G20 summit opens in Miami (draft, not verified).
- Tue Dec 15: Egypt's IMF program expires; OCI shareholders' meeting on its wind-up (draft).
- Thu Dec 17: CBE MPC (deposit 20%, lending 21%; desk-confirmed date); short selling resumes on the EGX (draft); ECB decision and press conference (ECB calendar: day 2 on 17/12/2026); Bank of England MPC (BoE: next due 17 December 2026, Bank Rate 4%); Micron results. Markets expect hikes by ECB and BoE (BigGo, single source; ECB deposit rate 2.50% per a preview).
- Fri Dec 18: Bank of Japan meeting ends (BoJ schedule: Dec 17 and 18); Ray Gunn arrives on Netflix.
- Egypt's November inflation was already out: urban 14.3% y/y (CAPMAS via Sada Elbalad English, Dec 10).
- No public holiday or EGX closure Dec 13-19 (data/holidays.json; calendar_facts). Coptic Christmas Jan 7.
- Src: ECB https://www.ecb.europa.eu/press/calendars/mgcgc/html/index.en.html ; BoE https://www.bankofengland.co.uk/monetary-policy/upcoming-mpc-dates ; BoJ https://www.boj.or.jp/en/mopo/mpmsche_minu/index.htm
- Chk: calendar_facts.py draft (desk/calendar.json, Polygon, TradingView) for Oracle, Meta, CBE, short selling; Sada Elbalad inflation https://see.news/volatility-pressures-gold-as-21-karat-hits-egp-6000
- Open: CBE announcement time; US retail sales, flash PMIs, other US data dates (BLS site blocked bots; not found); EGX short-selling restart and IMF expiry have draft/single-source basis; G20 Miami dates; Oracle date unconfirmed by company; market pricing for ECB/BoE single source.

### Egyptian football: Pyramids 20 straight wins; Ahly second; Zamalek draw
- Round 10 (Dec 9-10): Pyramids beat Petrojet 2-0, 30 points from 10 wins, 20th straight win in all competitions under Rulani Mokwena; Petrojet sacked coach Sayed Eid. Al Ahly won 2-1 at Ghazl El Mahalla (Shousha 11th for Ghazl; Ali Mahmoud equalised in the 15th-16th minute off a free-kick that went in via the goalkeeper per Goal.com; winner not captured); first league game under Sami Komsan. Zamalek 1-1 Al Masry (Chico Banza 35 seconds; El-Karoubi equalised 7th minute, Dongqiudi), then filed a refereeing complaint over Amin Omar and VAR Ahmed El-Ghandour.
- Table: Dongqiudi says Zamalek second on 23, four behind Pyramids; Goal.com says Al Ahly took second place after the draw. Pyramids 30.
- Confederation Cup: Al Ahly won 2-0 at ASCO Kara (Dec 6, Yasser Ibrahim 85th, Aqtay Abdallah stoppage time), two wins from two. Zamalek lead their Champions League group on 6 points after 1-0 at MC Alger (Ahmed Sherif penalty, Dec 4).
- Src: Dongqiudi https://m.dongqiudi.com/en/news/394088 (Pyramids) ; https://m.dongqiudi.com/en/news/386108 (Zamalek)
- Chk: Goal.com https://www.goal.com/en/news/video-al-ahly-accept-zamalek-s-gift-to-snatch-second-place-as-pyramids-pull-clear-at-the-top/blt628a3650506a8e45 ; Daily News Egypt (Ahly and Pyramids) https://africa.dailynewsegypt.com/al-ahly-ghazl-el-mahalla/ ; ASCO Kara: Daily News Egypt https://africa.dailynewsegypt.com/al-ahly-asco-kara-confederation-cup/
- Open: points totals conflict (Pyramids 30, Zamalek 23 = seven behind, not four; Ahly 21 by calculation vs "second place"); check table before printing. Zamalek's FIFA registration ban (Al-Masry Al-Youm) not cross-checked.

### Champions League matchday 6; Abu Dhabi Grand Prix
- Dec 8: Barcelona 2-1 Man City; Slavia Prague 5-3 Bayern; Aston Villa 1-1 PSG; Man Utd 1-1 Leipzig; Napoli 2-1 Club Brugge; AEK 3-3 Galatasaray; Villarreal 4-2 Sabah; Viking 3-2 Feyenoord (Anadolu, CBS Sports). Dec 9: Real Madrid 4-2 Arsenal (Mbappe scored in the 2nd and 19th minutes, passes Messi with 78 Champions League goals before 28; Arsenal conceded four first-half goals at home for the first time since Oct 1963, BBC, The National); Porto beat Liverpool at Anfield (Wirtz put Liverpool ahead in 60th; Porto won, Borja Sainz scored winner; score not stated); Dortmund beat Inter (Beier stoppage-time winner, BBC headline).
- F1, Dec 6 Yas Marina: Max Verstappen won from fourth on the grid (led from lap 57), Piastri +1.672s, Antonelli third; Russell 4th, Norris 5th after a five-second penalty; Hadjar pole, finished 8th; Red Bull took third in constructors from McLaren.
- Salah: groin injury at halftime of Trabzonspor's 2-0 Conference League win over Jablonec (Dec 10), doubtful for Fenerbahce (Yahoo Sports, single source).
- Src: Anadolu https://www.aa.com.tr/en/sports/barcelona-beat-man-city-2-1-as-slavia-prague-stun-bayern-5-3-in-champions-league/4152526 ; BBC https://www.bbc.co.uk/sport/football/articles/cmy0x20j9kq7o ; F1 https://www.formula1.com/en/latest/article/verstappen-storms-to-sensational-victory-over-piastri-in-abu-dhabi-thriller.4tjWMYdxUNZVi4Rh1DttkW
- Chk: CBS Sports https://www.cbssports.com/soccer/news/champions-league-matchday-6-tuesday-scores-barca-down-man-city-bayern-munich-upset-man-united-draw-more/live/ ; The National https://www.thenationalnews.com/sport/football/2026/12/10/kylian-mbappe-surpasses-messi-and-ronaldo-with-champions-league-records-against-arsenal/ ; The Race https://www.the-race.com/formula-1/f1-2026-abu-dhabi-grand-prix-race-result/
- Open: Porto-Liverpool score and scorers single source (BBC); Dortmund-Inter score; Salah story single source; Premier League weekend Dec 5-6 results (Chelsea 3-0 Liverpool, Arsenal 1-1 Tottenham) from Dawn and AP; Dec 12-13 fixtures and Champions League standings not researched.

### Tech and AI: Nvidia cuts Huang's pay to $1; Anthropic crypto rule
- Nvidia filings Dec 9 (delayed 10-Q, first late since 2006): Jensen Huang's base pay cut from $1.5m to $1, no bonuses until 2028; he forfeited unvested equity of about $189m; Nvidia says export-control penalties "reasonably possible"; Huang gave a three-hour classified House Intelligence interview Dec 10. Nvidia closed $125.51 Dec 10 (log), about 48% below Oct 6 record $239.24.
- Anthropic Dec 8 barred Claude from developing methods to break widely used cryptography (Reuters); OpenAI and Anthropic said Dec 6 their researchers independently found internet cryptography weaknesses.
- Microsoft: emergency patch Dec 10 for exploited IIS flaw CVE-2026-105519 (BleepingComputer, CyberScoop).
- Src: BBC https://www.bbc.co.uk/news/articles/cw62pd2vdv0go ; Reuters via Yahoo Finance https://ca.finance.yahoo.com/news/anthropic-bars-claude-methods-break-183557314.html
- Chk: Al Jazeera https://www.aljazeera.com/economy/2026/12/10/nvidia-cuts-jensen-huangs-pay-to-1-warns-of-material-penalties-risk ; BleepingComputer https://www.bleepingcomputer.com/news/security/anthropic-blocks-ai-assisted-cryptanalysis-amid-fears-of-ecc-weakness/ ; The Hacker News https://thehackernews.com/2026/12/openai-and-anthropic-confirm.html
- Open: Huang "extramarital affairs/Chinese spy" detail is BBC's wording, single outlet in notes; "48% below" is my arithmetic (125.51/239.24, earlier notes said 45% at 130.82).

### Culture: Guggenheim Abu Dhabi opens; GTA VI sweeps Game Awards; Diana dress sale
- Guggenheim Abu Dhabi opened to the public Fri Dec 11 on Saadiyat Island, Frank Gehry's final major building (Gehry died last December); admission AED 70 (about US$19) for adults; opening weekend celebration Dec 11-13 (AFAR). NPR: "casting a light on global pop art"; reported as larger than the New York Guggenheim.
- GTA VI won eight of nine nominations at The Game Awards (Dec 10, Los Angeles), including Game of the Year (Variety, GamesIndustry.biz).
- Diana's "revenge dress" sold for $5.8m ($7.2m with premium) at Sotheby's Dec 9 (BBC, single source). Frank Miller died at 69 (BBC, single source). Carthage Film Days open in Tunis Dec 12 to Dec 19 with Egypt as guest of honor (calendar draft, not verified). Saudi box office passed SAR 1bn ($267m) for the first time (Hollywood Reporter, single source).
- Src: NPR https://www.npr.org/2026/12/11/g-s1-158936/abu-dhabi-guggenheim-uae-art ; Variety https://variety.com/2026/gaming/awards/game-awards-2026-winners-list-1236968937/
- Chk: Wanderlust https://www.wanderlustmagazine.com/news/guggenheim-abu-dhabi-opens-welcome-to-the-worlds-newest-and-biggest-guggenheim/ ; AFAR https://www.afar.com/magazine/visiting-the-guggenheim-abu-dhabi-tickets-hours-tips ; GamesIndustry.biz https://www.gamesindustry.biz/gta-6-wins-eight-of-nine-nominations-at-the-game-awards-2026-including-goty
- Open: Red Sea and Cairo film festival results not found (search returned nothing); Carthage Film Days single draft source; BBC items (Diana, Miller) single source.

Dropped: Red Sea and Cairo film festivals (nothing found), Samsung glasses and Casgevy (single source), Costco profit (not in block), Bitcoin CoinDesk pieces (did not load), Egypt T-bill/Oracle details beyond date, Gold in Egypt Saturday second source (Open), US data calendar (Open).
