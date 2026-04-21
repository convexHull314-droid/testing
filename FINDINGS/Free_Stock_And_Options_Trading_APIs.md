# Free Stock and Options Trading APIs -- Comprehensive Research Report

**Last Updated:** April 2026
**Scope:** Free and freemium APIs for stock quotes, options data, and algorithmic trading

---

## Executive Summary

The landscape of free stock and options trading APIs in 2025-2026 is rich but fragmented. No single free API provides everything -- real-time data, full options chains with Greeks, trading capabilities, and unlimited requests. The right choice depends heavily on your use case.

**Top Picks at a Glance:**

| Use Case | Recommended API | Why |
| --- | --- | --- |
| Options analysis + Greeks | **Tradier Sandbox** or **Alpaca Free** | Best free options chain/Greeks coverage |
| Paper/live algorithmic trading | **Alpaca Markets** | Commission-free, full paper trading, options support |
| Quick prototyping (Python) | **yfinance** | No API key, instant access, options chains included |
| Fundamentals + technicals | **Alpha Vantage** or **Finnhub** | Broad coverage of company data |
| Real-time stock streaming | **Alpaca Free** or **Finnhub Free** | WebSocket support on free tiers |
| Backtesting historical data | **yfinance** + **Alpha Vantage** | Long historical data, no cost |
| Professional-grade options data | **MarketData.app Free** or **Theta Data** | OPRA-sourced options data |
| Full brokerage API access | **Interactive Brokers** or **Schwab** | Requires funded account, but API is free |

---

## Master Comparison Table

| Feature | Alpaca | Polygon/Massive | yfinance | Alpha Vantage | Tradier | IBKR | Schwab | Finnhub | Twelve Data | MarketData.app |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **Free Tier** | Yes | Limited | Yes (no key) | Yes (25/day) | Sandbox only | With account | With account | Yes (60/min) | Yes (800/day) | Yes (100/day) |
| **Real-time Stocks** | IEX only | Paid | ~15min delay | EOD free | Delayed 15min | With subscription | With account | Yes (US) | Yes (US) | 24hr delayed |
| **Options Chains** | Yes | Paid | Yes | Paid | Yes (delayed) | Yes | Yes | Limited | No | Yes (delayed) |
| **Options Greeks** | Yes | Paid | No | No | Hourly (paid) | Yes | Yes | No | No | Yes |
| **Historical Stock** | Since 2016 | Since 2004 | 20+ years | 20+ years | Yes | Extensive | Yes | Yes | Yes | 1 year free |
| **Historical Options** | Yes | Paid | Limited | Paid | No | Yes | Yes | No | No | Yes |
| **Paper Trading** | Yes | No | No | No | No | Yes | No | No | No | No |
| **Live Trading** | Yes | No | No | No | Yes | Yes | Yes | No | No | No |
| **WebSocket** | Yes (30 sym) | Paid | Yes | No | Yes | Yes | Yes | Yes | Yes (8 trial) | No |
| **Fundamentals** | No | Yes (paid) | Yes | Yes | No | Yes | Yes | Yes | Yes | No |
| **Rate Limit (free)** | 200/min | 5/min | Unofficial | 25/day | Unknown | N/A | 120/min | 60/min | 8/min | 100/day |
| **Auth Required** | API Key | API Key | None | API Key | API Key | Account | OAuth2 | API Key | API Key | API Key |

---

## Individual API Deep-Dives

---

### 1. Alpaca Markets

**Website:** [https://alpaca.markets](https://alpaca.markets)
**Documentation:** [https://docs.alpaca.markets](https://docs.alpaca.markets)

#### Overview

Alpaca is a commission-free brokerage with an API-first design, making it the top choice for algorithmic traders. It offers both paper and live trading for stocks and options through a clean REST API and WebSocket streams.

#### Free Tier Details

| Aspect | Details |
| --- | --- |
| Cost | $0 (free plan) |
| Rate Limit | 200 requests/minute |
| Stock Data | IEX exchange real-time; 15-minute delayed for full market |
| Options Data | Indicative (delayed) feed; up to 200 quotes max |
| Historical Data | Since 2016 (stocks); 15-minute delay restriction on latest data |
| WebSocket | 30 symbols maximum |
| Paper Trading | Fully enabled, options enabled by default |

#### Options Support

- **Options Contracts Endpoint:** `/v2/options/contracts` -- query by underlying symbol, expiration, strike, type (call/put)
- **Options Trading:** Paper trading enabled by default; production requires approval (Levels 1-3)
- **Order Types:** Market, limit, stop, stop-limit (stop types single-leg only)
- **Greeks:** Available through market data API
- **Historical Options:** Available (bars, trades, quotes, snapshots)
- **Exercise/Assignment:** API endpoints for exercising contracts; auto-exercise ITM at expiry

#### Trading Levels

| Level | Strategies |
| --- | --- |
| 0 | Disabled |
| 1 | Covered calls, cash-secured puts |
| 2 | Level 1 + buy calls/puts |
| 3 | Level 1-2 + call/put spreads |

#### Paid Upgrade ($99/month -- Algo Trader Plus)

- All US exchanges real-time (SIP feed, 100% market volume)
- 10,000 requests/min
- Unlimited WebSocket symbols
- OPRA feed for options (1,000 quotes max)

#### SDKs

- Python (`alpaca-py`), JavaScript, Go, C#
- Community libraries in many other languages
- GitHub: [github.com/alpacahq](https://github.com/alpacahq)

#### Pros

- Commission-free stock and options trading
- Full-featured paper trading environment
- Clean, modern REST API with WebSocket streaming
- Options trading with Greeks and historical data
- Active community and good documentation
- Supports crypto trading as well

#### Cons

- Free tier limited to IEX exchange data only (not full market)
- Options still relatively new; no multi-leg orders beyond spreads
- 30-symbol WebSocket limit on free plan
- Paper trading NTAs (non-trade activities) delayed until next day
- No fundamental data

---

### 2. Polygon.io (now Massive)

**Website:** [https://polygon.io](https://polygon.io) (redirects to [https://massive.com](https://massive.com))
**Note:** Polygon.io rebranded to Massive in late 2025/early 2026.

#### Overview

Polygon (Massive) provides institutional-grade market data covering all US exchanges and dark pools. It is one of the most comprehensive data providers, but the free tier has become very limited after the rebrand.

#### Free Tier Details

| Aspect | Details |
| --- | --- |
| Cost | Free plan available but severely limited |
| Rate Limit | ~5 requests/minute on free tier |
| Stock Data | Delayed end-of-day data |
| Options Data | Not available on free tier |
| Historical Data | Limited (stocks from 2004 on paid plans) |

#### Options Support (Paid Only)

- All US options trades and quotes
- Options chains, snapshots, and aggregates
- Historical options data
- Greeks and implied volatility

#### Pricing

- Individual plans start at ~$99/month
- Covers stocks, options, indices, currencies, futures
- Business pricing available separately

#### SDKs

- Python, JavaScript/Node.js, Go, Rust, Kotlin, PHP
- REST API and WebSocket streaming

#### Pros

- Extremely comprehensive data (all US exchanges + dark pools)
- Tick-level historical data back to 2004
- Excellent documentation and developer experience
- Flat-file bulk data downloads available

#### Cons

- Free tier is practically unusable for serious work
- Options data requires paid subscription
- Rebranding to Massive created confusion
- Expensive compared to alternatives for individual developers
- No trading capabilities (data only)

---

### 3. Yahoo Finance (yfinance)

**Website:** [https://github.com/ranaroussi/yfinance](https://github.com/ranaroussi/yfinance)
**PyPI:** [https://pypi.org/project/yfinance/](https://pypi.org/project/yfinance/)

#### Overview

yfinance is an open-source Python library (23.1k GitHub stars) that scrapes data from Yahoo Finance. It requires no API key, no registration, and provides surprisingly comprehensive data -- including options chains. Version 1.3.0 was released April 2026.

#### Free Tier Details

| Aspect | Details |
| --- | --- |
| Cost | Completely free (open source, Apache license) |
| API Key | Not required |
| Rate Limit | Unofficial; Yahoo may throttle or block heavy usage |
| Stock Data | Near-real-time quotes (~15 min delay), 20+ year history |
| Options Data | Current option chains (calls and puts) with market data |
| Fundamental Data | Full company financials, analyst estimates, earnings |

#### Options Support

- **Option Chains:** `ticker.options` returns available expiration dates; `ticker.option_chain(date)` returns calls and puts DataFrames
- **Available Fields:** Strike, last price, bid, ask, volume, open interest, implied volatility, change, percent change
- **Greeks:** Not directly provided (must calculate from IV and other fields)
- **Historical Options:** Not available (current chains only)
- **Expiration Dates:** Full list of available expirations

#### Key Features (v1.3.0)

- `Ticker` / `Tickers` for single/multi-symbol data
- `download()` for bulk historical data
- `WebSocket` and `AsyncWebSocket` for streaming
- `Search` for quote and news lookups
- `Screener` and `EquityQuery` for market screening
- `Sector` and `Industry` analytics

#### SDKs

- Python only (but it is the de facto standard for Python finance)
- Install: `pip install yfinance`

#### Pros

- Completely free with no API key needed
- Extremely easy to get started (one line of code)
- Comprehensive stock data: quotes, history, financials, analyst data
- Options chains with implied volatility
- Very active community (23k+ GitHub stars)
- WebSocket support for real-time streaming (v1.0+)
- Works great for backtesting with long historical data

#### Cons

- **Not officially supported by Yahoo** -- can break without notice
- Yahoo may block IPs that make too many requests
- No guaranteed uptime or SLA
- Options data is current snapshot only (no historical options)
- No Greeks (must calculate yourself from implied volatility)
- Data quality can be inconsistent (splits, dividends sometimes wrong)
- Personal use only per Yahoo's terms of service
- Python only -- no REST API for other languages
- No trading capabilities

---

### 4. Alpha Vantage

**Website:** [https://www.alphavantage.co](https://www.alphavantage.co)
**Documentation:** [https://www.alphavantage.co/documentation/](https://www.alphavantage.co/documentation/)

#### Overview

Alpha Vantage is a well-established financial data API with broad coverage of stocks, forex, crypto, commodities, economic indicators, and 50+ technical indicators. The free tier is functional but very limited at 25 requests/day.

#### Free Tier Details

| Aspect | Details |
| --- | --- |
| Cost | Free API key available |
| Rate Limit | **25 requests per day** (previously 5/min, reduced significantly) |
| Stock Data | Daily OHLCV (latest 100 data points), weekly, monthly |
| Real-time Quotes | End-of-day only on free tier |
| Options Data | **Not available on free tier** (premium only) |
| Fundamentals | Some endpoints available |

#### Options Support (Premium Only)

- Realtime options data
- Historical options data
- Put-call ratio (realtime and historical)
- Volume-to-open-interest ratio

#### Stock Data Endpoints

- **TIME_SERIES_DAILY** (free): Latest 100 data points, 20+ year history on premium
- **TIME_SERIES_WEEKLY/MONTHLY** (free): Full history
- **GLOBAL_QUOTE** (free): End-of-day quote
- **Intraday** (premium): 1min to 60min intervals, extended hours
- **Bulk Quotes** (premium): Up to 100 symbols per request

#### Additional Data

- **50+ Technical Indicators:** SMA, EMA, MACD, RSI, Bollinger Bands, etc.
- **Fundamentals:** Financial statements, earnings, dividends, splits
- **Forex:** 150+ currency pairs
- **Crypto:** Major cryptocurrencies
- **Commodities:** Gold, silver, oil, agricultural
- **Economic Indicators:** GDP, CPI, unemployment, Fed funds rate
- **AI Features:** News sentiment, earnings call transcripts

#### Pricing

| Plan | Rate | Price |
| --- | --- | --- |
| Free | 25/day | $0 |
| 75/min | Premium support | $49.99/month |
| 150/min | Premium support | $99.99/month |
| 300/min | Premium support | $149.99/month |
| 600/min | Premium support | $199.99/month |
| 1200/min | Premium support | $249.99/month |

#### SDKs

- Official examples: Python, Node.js, PHP, C#/.NET
- 1,000+ community libraries across 20+ languages
- MCP Server available for LLM integration
- Excel/Google Sheets add-ons

#### Pros

- Extremely broad data coverage (stocks, forex, crypto, commodities, economic)
- 50+ technical indicators built in
- Good fundamental data
- Many community libraries
- MCP server for AI integration

#### Cons

- **Free tier reduced to 25 requests/day** (was 5/min previously) -- nearly unusable for development
- Options data is premium only
- No real-time data on free tier
- No trading capabilities
- Historical daily data limited to 100 points on free tier
- No WebSocket streaming

---

### 5. Tradier

**Website:** [https://tradier.com](https://tradier.com)
**Documentation:** [https://docs.tradier.com](https://docs.tradier.com)

#### Overview

Tradier is an API-first brokerage that provides both trading and market data APIs. It is particularly strong for options trading, processing over 1 billion API calls per month. The free sandbox provides delayed data for development.

#### Free Tier (Sandbox)

| Aspect | Details |
| --- | --- |
| Cost | Free sandbox API access |
| Stock Data | 15-minute delayed equities |
| Options Data | 15-minute delayed options |
| Index Data | Not available in sandbox |
| Greeks | **Not available in sandbox** (hourly updates on production via ORATS) |
| Trading | Sandbox paper trading only |

#### Options Support

- **Options Chains:** Full chain data via API endpoints
- **Expirations:** List available expiration dates per symbol
- **Greeks:** Via ORATS integration, updated hourly (brokerage accounts only)
- **Streaming:** HTTP and WebSocket streaming for market data
- **OCC Symbology:** Standard options contract formatting
- **Real-time Data:** Available to Tradier brokerage account holders only

#### Live Trading (Requires Brokerage Account)

- Commission-free options and stock trading
- Full order management API
- Account management endpoints
- Integration with 100+ third-party platforms (including TradingView)
- Futures trading available

#### Notable Features

- **MCP Server:** Recently launched hosted MCP server for AI/LLM integration with trading accounts
- **Embedded Finance:** White-label brokerage API for fintech companies
- **Advisor API:** For investment advisors managing multiple accounts

#### SDKs

- REST API with comprehensive documentation
- No official SDKs but straightforward REST endpoints
- Community libraries available

#### Pros

- Excellent options-focused API with OCC standard symbology
- Free sandbox for development and testing
- Commission-free trading on brokerage accounts
- API-first architecture designed for developers
- 100+ platform integrations
- MCP server for AI integration
- Futures trading support

#### Cons

- Real-time data requires brokerage account
- Greeks not available in free sandbox
- No fundamental data endpoints
- Sandbox has no index data
- Must open brokerage account for production access
- Less comprehensive market data compared to data-only providers

---

### 6. Interactive Brokers (IBKR)

**Website:** [https://www.interactivebrokers.com](https://www.interactivebrokers.com)
**API Docs:** [https://www.interactivebrokers.com/en/trading/ib-api.php](https://www.interactivebrokers.com/en/trading/ib-api.php)

#### Overview

Interactive Brokers is the gold standard for professional algorithmic trading. Their API provides access to 170 markets across 40 countries, covering stocks, options, futures, forex, bonds, and funds. The API itself is free with a funded account, but market data subscriptions may apply.

#### Access Details

| Aspect | Details |
| --- | --- |
| Cost | Free API with funded IBKR account |
| Account Minimum | $0 (IBKR Lite) or $0 (IBKR Pro, but funding required for trading) |
| Market Data | Free delayed data; real-time requires subscriptions ($1.50-$10+/month per exchange) |
| Options Data | Full options chains, Greeks, historical data |
| Paper Trading | Full paper trading account available |

#### Three API Solutions

1. **Web API** (newest): REST + WebSocket, broadest capabilities including account opening and management
2. **TWS API** (most popular): Connects through Trader Workstation; supports C++, C#, Java, Python, ActiveX
3. **FIX API** (institutional): Industry-standard FIX protocol, requires dedicated connectivity

#### Options Support

- Complete options chains for all supported markets
- Real-time Greeks (delta, gamma, theta, vega, rho)
- Historical volatility data
- All order types supported including complex multi-leg strategies
- Options analytics and scanning
- Portfolio margining

#### Trading Capabilities

- All asset classes: stocks, options, futures, forex, bonds, funds, crypto
- Advanced order types (bracket, trailing stop, algorithmic)
- Margin and short selling
- Extended and overnight trading hours
- Global market access

#### SDKs

- **TWS API:** Python, Java, C++, C#, ActiveX, RTD, DDE
- **Web API:** REST + WebSocket (language-agnostic)
- **Community:** R (IBrokers), MATLAB integrations

#### Pros

- Most comprehensive market and trading coverage available
- Professional-grade infrastructure used by hedge funds
- All options strategies supported including exotics
- Global market access (170 markets, 40 countries)
- Paper trading available
- Very low commissions
- Extensive educational resources (IBKR Campus)

#### Cons

- Steep learning curve (complex API)
- TWS API requires running Trader Workstation or IB Gateway locally
- Market data subscriptions add cost for real-time data
- Account approval process can be slow
- API can be finicky and error-prone
- Documentation, while extensive, can be hard to navigate
- Not truly "free" -- requires funded account for meaningful use

---

### 7. Charles Schwab API (formerly TD Ameritrade)

**Website:** [https://developer.schwab.com](https://developer.schwab.com)

#### Overview

Charles Schwab absorbed TD Ameritrade in 2023-2024 and launched a new developer portal to replace the popular TDA API. The Schwab API provides market data and trading capabilities for account holders, but the transition has been rocky.

#### Access Details

| Aspect | Details |
| --- | --- |
| Cost | Free with Schwab brokerage account |
| Authentication | OAuth 2.0 (more complex than API key) |
| Rate Limit | ~120 requests/minute |
| Options Data | Full options chains with Greeks |
| Trading | Yes, with approved account |

#### Key Endpoints (Trader API - Individual)

- **Market Data:** Quotes, price history, options chains, movers
- **Options Chains:** Full chain data with Greeks (delta, gamma, theta, vega)
- **Trading:** Order placement, modification, cancellation
- **Account:** Positions, balances, transaction history

#### Options Support

- Full options chains with configurable filters
- Greeks included in chain data
- Options strategies analysis
- All standard order types for options

#### SDKs

- REST API with OAuth 2.0 authentication
- No official SDKs from Schwab
- Community Python libraries: `schwab-py` (formerly `tda-api`)

#### Pros

- Free API with brokerage account (no data fees for basic quotes)
- Full options chains with Greeks
- Trading capability
- Large established brokerage

#### Cons

- OAuth 2.0 authentication is significantly more complex than API keys
- Requires active Schwab brokerage account
- Transition from TDA API caused major disruptions
- Developer portal has had reliability issues
- Limited documentation compared to TDA era
- No paper trading API (yet)
- Community tools still catching up post-migration

---

### 8. Webull API

**Website:** [https://www.webull.com](https://www.webull.com)

#### Overview

Webull has a limited developer/API offering. While popular as a retail trading app, their official API capabilities are minimal compared to competitors like Alpaca or IBKR.

#### Current State (2025-2026)

| Aspect | Details |
| --- | --- |
| Official API | Very limited; no comprehensive public developer portal |
| Options Data | Available through the app, but limited API access |
| Trading API | Not publicly available as a full REST API |
| Documentation | Sparse |

#### Notable Points

- Webull's primary focus is their mobile/desktop app, not API access
- Some unofficial/community reverse-engineered libraries exist (e.g., `webull-python`) but these are fragile and can break
- No official SDK or developer program comparable to Alpaca or IBKR
- Paper trading available in the app but not through a supported API

#### Pros

- Commission-free trading in the app
- Good options trading features in the app UI

#### Cons

- No real developer API platform
- Unofficial libraries are unreliable and may violate ToS
- Cannot be recommended for API-based trading or data access
- No official SDK support

---

### 9. Finnhub

**Website:** [https://finnhub.io](https://finnhub.io)
**Documentation:** [https://finnhub.io/docs/api](https://finnhub.io/docs/api)

#### Overview

Finnhub provides a comprehensive financial data API with an unusually generous free tier. It covers stocks, forex, crypto, bonds, ETFs, and alternative data (patents, lobbying, government contracts). However, options data support is very limited.

#### Free Tier Details

| Aspect | Details |
| --- | --- |
| Cost | Free API key |
| Rate Limit | 60 API calls/minute (30 calls/second hard cap across all tiers) |
| Stock Data | Real-time US stock data |
| Options Data | Very limited (institutional holdings show put/call, but no full chains) |
| Fundamentals | Company profiles, financials, earnings, estimates |
| Alternative Data | Patents, lobbying, government contracts, congressional trading |

#### Data Coverage

- **Stock Market:** Real-time quotes, candles (OHLCV), tick-level trades, NBBO data
- **Fundamentals:** Company profiles, financial statements, earnings, revenue estimates, analyst recommendations
- **Ownership:** Institutional holdings, fund ownership, insider transactions, congressional trading
- **Alternative Data:** Patents (USPTO), lobbying, government contracts, H1B visas, FDA meetings, supply chain
- **News & Sentiment:** Company news with sentiment scores, social sentiment, press releases
- **Regulatory:** SEC filings (10-K, 10-Q, 8-K), filing sentiment analysis
- **ESG:** Environmental, social, governance scores
- **ETFs/Mutual Funds:** Profiles, holdings, sector/country exposure
- **Technical Analysis:** Pattern recognition, indicators, support/resistance
- **Economic Data:** Calendar, historical economic indicators

#### Options Support

- Very limited on free or standard plans
- No full options chain endpoint on basic tiers
- Institutional holdings data includes some options-related fields (put/call positions)
- Options data may be available on premium tiers ($49.99+/month)

#### Pricing

| Plan | Price |
| --- | --- |
| Free | $0 (60 calls/min) |
| Basic Market Data | $49.99/month |
| Standard Market Data | $129.99/month |
| Professional Market Data | $199.99/month |
| All-Access | $3,500/month |

#### SDKs

- Official: Python (`finnhub-python`)
- Community: JavaScript, Go, Ruby, and others
- REST API (language-agnostic)
- Integration with Finsheet for Excel/Google Sheets

#### Pros

- Very generous free tier (60 calls/min with real-time US data)
- Exceptionally broad data coverage including unique alternative data
- ESG scores, congressional trading, patent data
- Good fundamental data
- WebSocket streaming available

#### Cons

- Options data is very limited, especially on free tier
- No trading capabilities
- 30 calls/second hard cap even on paid plans
- Alternative data is interesting but niche
- Documentation can be inconsistent

---

### 10. Twelve Data

**Website:** [https://twelvedata.com](https://twelvedata.com)
**Documentation:** [https://twelvedata.com/docs](https://twelvedata.com/docs)

#### Overview

Twelve Data provides global market data covering 1M+ instruments across 50+ countries, with 100+ technical indicators and comprehensive fundamental data. However, it does not support options data.

#### Free Tier Details

| Aspect | Details |
| --- | --- |
| Cost | Free |
| Rate Limit | 8 credits/minute (~8 API calls/min), 800/day |
| Stock Data | Real-time US equities and ETFs |
| Forex | Real-time forex data |
| Crypto | Real-time crypto data |
| Options | **Not supported** |
| Technical Indicators | 100+ available |

#### Data Coverage

- **Time Series:** Historical OHLCV from 1min to 1month intervals
- **Quotes:** Latest price, OHLCV, volume, change
- **Fundamentals:** Company profiles, financials, earnings, dividends, splits
- **Analysis:** Analyst ratings, price targets, earnings estimates
- **Technical Indicators:** 100+ indicators (SMA, EMA, MACD, RSI, Bollinger, etc.)
- **Global Coverage:** 50+ countries, 84 markets

#### Pricing

| Plan | Price | Credits/min |
| --- | --- | --- |
| Basic (Free) | $0 | 8/min (800/day) |
| Grow | $79/month | 377/min |
| Pro | $229/month | 1,597/min |
| Ultra | $999/month | 10,946/min |

#### SDKs

- Official: Python, R
- MCP Server for AI assistants
- OpenAPI spec for auto-generating clients
- Community: C#, JavaScript, PHP, Go, TypeScript
- Excel and Google Sheets add-ons

#### Pros

- Real-time US stock data on free tier
- 100+ technical indicators built in
- 1M+ instruments across 50+ countries
- Good fundamental data
- Clean, well-documented API
- Student/startup discounts (20%)

#### Cons

- **No options data at all**
- Free tier is only 8 calls/minute (800/day)
- WebSocket limited to 8 trial credits on free tier
- Pre/post-market data requires Pro plan or higher

---

### 11. CBOE Options Data

**Website:** [https://www.cboe.com/market_data_services/](https://www.cboe.com/market_data_services/)

#### Overview

CBOE (Chicago Board Options Exchange) is the largest US options exchange operator, handling 13.48M average daily options contracts. However, CBOE does not offer a free developer API. Their data is distributed through authorized vendors.

#### Access Details

| Aspect | Details |
| --- | --- |
| Free API | **None** -- CBOE does not offer a public free API |
| Data Access | Through 100+ authorized data vendors |
| Direct Feeds | Require commercial licensing and direct connectivity |
| Free Data | Canadian equities real-time data (NEO Exchange) is free |

#### Products

- **Cboe Global Indices Feed:** 1,600+ streaming indices (including VIX)
- **Cboe One US Feed:** Consolidated view across 4 CBOE equities exchanges
- **Cboe Global Cloud:** Internet-based access to international market data
- **Options Lite:** Simplified options data product

#### How to Access CBOE Options Data for Free

CBOE data is available indirectly through:
- **Alpha Vantage** (authorized vendor)
- **Twelve Data** (Cboe Europe real-time data add-on)
- **Finnhub** (various data)
- **Other authorized vendors** (Bloomberg, Refinitiv, FactSet, Databento, Theta Data)

#### Pros

- The authoritative source for US options data
- VIX and CBOE proprietary indices

#### Cons

- No free direct API access
- Must go through third-party vendors
- Commercial licensing required for direct feeds
- Not practical for individual developers without a vendor intermediary

---

### 12. Additional Notable APIs

#### MarketData.app

**Website:** [https://marketdata.app](https://marketdata.app)

A focused API providing stock and options data with OPRA-sourced options chains including Greeks.

| Aspect | Details |
| --- | --- |
| Free Tier | 100 requests/day, 24-hour delayed data, 1 year history |
| Options Data | Full OPRA chains with Greeks, IV, bid/ask, volume, OI |
| Paid Plans | Starter $12/mo, Trader $30/mo, Quant $125/mo |
| Real-time (Trader) | Stocks and options, non-professional only |
| Testing | No registration needed for AAPL data |

**Best For:** Developers who need options Greeks and IV data at a low cost. The $30/month Trader plan provides real-time options with unlimited history.

#### OpenBB

**Website:** [https://openbb.co](https://openbb.co)

An open-source AI-powered financial research platform that aggregates data from multiple providers.

| Aspect | Details |
| --- | --- |
| Open Source | Yes (Open Data Platform) |
| Commercial | OpenBB Workspace (paid) |
| Data Sources | Aggregates from multiple providers (Alpha Vantage, Polygon, FRED, etc.) |
| Options | Via connected data providers |

**Best For:** Researchers and analysts who want an integrated platform rather than raw API access. Requires configuring individual data provider API keys.

#### Theta Data

**Website:** [https://thetadata.com](https://thetadata.com)

Specialized in options data with institutional-grade historical depth.

| Aspect | Details |
| --- | --- |
| Focus | Historical options data specialist |
| Coverage | Full OPRA options data, Greeks, IV surfaces |
| Free Tier | Limited free access available |
| Pricing | Usage-based; competitive for options data |

**Best For:** Quantitative researchers needing deep historical options data for backtesting volatility strategies.

#### Databento

**Website:** [https://databento.com](https://databento.com)

Pay-as-you-go market data platform with self-service access.

| Aspect | Details |
| --- | --- |
| Model | Pay-as-you-go (no subscription required) |
| Coverage | Real-time and historical US market data |
| Options | US options data available |
| Integration | Python, C++, Rust SDKs |

**Best For:** Developers who need occasional bulk data downloads without monthly commitments.

---

## Best API by Use Case

### Day Trading / Algorithmic Trading

**Winner: Alpaca Markets**

- Commission-free stock and options trading via API
- Paper trading to test strategies
- Real-time IEX data on free tier
- WebSocket streaming for live price updates
- Straightforward API key authentication

**Runner-up: Interactive Brokers** -- more markets and asset classes, but steeper learning curve and requires running TWS/IB Gateway.

### Options Analysis & Research

**Winner: Alpaca Markets (free) / MarketData.app (low cost)**

- Alpaca provides free options chains with Greeks and historical data
- MarketData.app offers full OPRA chains with Greeks for 100 free requests/day
- For production use, MarketData.app's $30/month Trader plan is excellent value

**Runner-up: Tradier** -- great options data but Greeks require brokerage account.

### Backtesting Strategies

**Winner: yfinance + Alpha Vantage**

- yfinance: 20+ years of free stock history, no API key needed, instant pandas DataFrames
- Alpha Vantage: Weekly/monthly data with technical indicators
- Combine both for comprehensive historical coverage

**Runner-up: Alpaca** -- good historical data since 2016 with higher rate limits.

### Fundamentals & Company Research

**Winner: Finnhub (free tier)**

- 60 calls/minute with real-time US data
- Company financials, earnings, analyst estimates
- Unique alternative data (congressional trading, patents, supply chain)
- ESG scores

**Runner-up: Alpha Vantage** -- broader economic data and technical indicators, but severely limited free tier (25/day).

### Quick Prototyping / Learning

**Winner: yfinance**

- Zero setup: `pip install yfinance` and start coding
- No API key registration
- Intuitive Pythonic API
- Great for Jupyter notebooks and data science workflows

### Global Markets

**Winner: Interactive Brokers**

- 170 markets across 40 countries
- All asset classes
- Professional-grade data and execution

**Runner-up: Twelve Data** -- 1M+ instruments across 50+ countries for data only.

### Building a Trading App / Fintech Product

**Winner: Tradier (Embedded Finance) or Alpaca (Broker API)**

- Both offer white-label brokerage APIs
- Tradier: Established, 100+ platform integrations, MCP server
- Alpaca: Modern API design, good developer experience

---

## Key Trends (2025-2026)

1. **Free tier shrinkage:** Alpha Vantage cut from 5 calls/min to 25 calls/day. Polygon.io (now Massive) significantly reduced free access. The trend is toward more restrictive free tiers.

2. **Options API maturation:** Alpaca and MarketData.app have improved free/low-cost options data access significantly. Options data is becoming more accessible to retail developers.

3. **AI/LLM integration:** Tradier, Alpha Vantage, and Twelve Data now offer MCP servers for direct AI assistant integration. OpenBB launched AI-powered "Skills" for agent workflows.

4. **Consolidation:** Polygon.io rebranded to Massive, TD Ameritrade was absorbed by Schwab. The landscape is consolidating.

5. **Commission-free options trading APIs:** Alpaca's commission-free options API is a significant development, making algorithmic options trading accessible to individual developers.

---

## Conclusion: Top Picks

### Best Overall Free API: **Alpaca Markets**

Alpaca offers the most complete free package: commission-free trading (stocks + options), paper trading, market data (IEX real-time), options chains with Greeks, historical data, WebSocket streaming, and a clean modern API. For developers building trading bots or doing options research, Alpaca is the clear starting point.

### Best for Quick Data Access: **yfinance**

For Python developers who just need market data fast, yfinance cannot be beat. No API key, no registration, comprehensive data including options chains, and a massive community. Just be aware it can break since it is an unofficial Yahoo Finance scraper.

### Best Free Options Data: **Alpaca Markets + MarketData.app**

Alpaca provides free options chains with Greeks and historical data through their indicative feed. MarketData.app adds 100 free daily requests with full OPRA options data. Together they cover most options research needs at zero cost.

### Best for Serious Algorithmic Trading: **Interactive Brokers**

When you outgrow free APIs and need professional-grade execution across global markets with full options strategies, IBKR is the industry standard. The API is free with an account; you pay only for market data subscriptions and commissions.

### Best Value Paid Upgrade: **MarketData.app Trader Plan ($30/month)**

For $30/month, you get real-time stocks and options data, unlimited history, and full OPRA chains with Greeks -- the best price-to-value ratio for options data in the market.

---

*Report compiled from direct API documentation, pricing pages, and developer resources as of April 2026. Pricing and features are subject to change. Always verify current terms on the provider's website before making decisions.*
