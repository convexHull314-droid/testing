# Top 5 Swing Trading Analysis Methods — Research Findings

## Executive Summary

This report identifies and analyzes the **5 most popular technical analysis methods** used by swing traders, and maps each method to the specific **Alpaca API data** required to implement it programmatically.

**The 5 Methods:**
1. Moving Average Crossover Systems (SMA/EMA)
2. Relative Strength Index (RSI)
3. MACD (Moving Average Convergence Divergence)
4. Bollinger Bands + Volume Analysis (OBV/VWAP)
5. Fibonacci Retracement Levels

**Key Finding:** All 5 methods can be implemented using a single Alpaca API endpoint — `StockBarsRequest` with daily timeframe — which returns OHLCV + VWAP + trade_count. Alpaca has **no built-in technical indicator endpoints**, so all indicators must be computed client-side using libraries like `pandas-ta`, `ta-lib`, or manual calculation with `pandas`/`numpy`.

---

## Method 1: Moving Average Crossover Systems

### What It Is
Moving averages smooth price data by calculating the average closing price over N periods. Swing traders use two MAs of different periods (fast + slow) and trade the crossovers between them.

### Types
| Type | Calculation | Responsiveness | Best For |
| --- | --- | --- | --- |
| SMA | Arithmetic mean of N closes | Slowest | Long-term trend identification (50/200) |
| EMA | Exponentially weighted, recent prices weighted more | Fastest | Swing trading signal generation |
| WMA | Linearly weighted | Middle | Less commonly used |

**EMA is the consensus choice for swing trading** due to faster response to price changes.

### Key Periods
| Period | Role |
| --- | --- |
| 9-10 day | Fast signal line for crossovers |
| 20-21 day | Primary swing MA, dynamic support/resistance |
| 50 day | Medium-term trend, institutional reference |
| 100 day | Intermediate trend bridge |
| 200 day | Long-term trend "line in the sand" |

### Signals
| Signal | Condition | Meaning |
| --- | --- | --- |
| Golden Cross | 50 SMA crosses above 200 SMA | Major bullish signal |
| Death Cross | 50 SMA crosses below 200 SMA | Major bearish signal |
| 9/21 EMA Bullish | 9 EMA crosses above 21 EMA | Short-term buy signal |
| 9/21 EMA Bearish | 9 EMA crosses below 21 EMA | Short-term sell signal |
| Price-MA Bounce | Price pulls back to MA and bounces | Trend continuation entry |

### Entry/Exit for Swing Trading
- **Entry (Long):** 9 EMA crosses above 21 EMA, or price bounces off 20/50 EMA in uptrend
- **Entry (Short):** 9 EMA crosses below 21 EMA, or price rejects at 20/50 EMA in downtrend
- **Exit:** Opposite crossover, or price closes below trailing EMA
- **Holding period:** 5-20 trading days

### Strengths
- Simple and objective — easy to automate
- Institutional investors watch 50/200 MAs, creating self-fulfilling support/resistance
- Filters short-term noise effectively

### Weaknesses
- Lagging indicator — signals come after the move starts
- Whipsaws in sideways/choppy markets
- May miss the beginning of strong trends

### Data Required
- **Close prices** (primary input)
- Period settings (9, 21, 50, 200, etc.)
- Minimum history: 200+ daily bars for 200-day MA

---

## Method 2: Relative Strength Index (RSI)

### What It Is
A momentum oscillator (0-100) measuring the speed and magnitude of recent price changes. Created by J. Welles Wilder Jr. (1978). Standard period: 14.

### Formula
```
RSI = 100 - (100 / (1 + RS))
RS = Average Gain / Average Loss over N periods

Wilder's Smoothing (after first calculation):
  Avg Gain = ((Prev Avg Gain * 13) + Current Gain) / 14
  Avg Loss = ((Prev Avg Loss * 13) + Current Loss) / 14
```

### Signals
| Signal | Condition | Interpretation |
| --- | --- | --- |
| Overbought | RSI > 70 | Potential pullback |
| Oversold | RSI < 30 | Potential bounce |
| Bullish Divergence | Price lower low, RSI higher low | Downward momentum weakening |
| Bearish Divergence | Price higher high, RSI lower high | Upward momentum weakening |
| Centerline Cross Up | RSI crosses above 50 | Momentum shifting bullish |
| Failure Swing (Bull) | RSI drops below 30, bounces, retests above 30, breaks prior RSI high | Strong reversal signal |

### Adjusted Levels for Trend Context
| Market Condition | Overbought | Oversold |
| --- | --- | --- |
| Normal/ranging | 70 | 30 |
| Strong uptrend | 80 | 40 |
| Strong downtrend | 60 | 20 |

### Popular Swing Trading Strategies
1. **RSI Bounce:** Buy when RSI crosses back above 30 after being oversold
2. **RSI + 50 SMA:** Only take RSI signals in the direction of the MA trend
3. **RSI Divergence:** Enter on divergence confirmation + candlestick pattern
4. **RSI Failure Swing:** Pure RSI pattern, no price divergence needed
5. **RSI Range Shift:** Buy at 40-50 pullback in bullish range (40-90)

### RSI Variants
| Variant | Sensitivity | Best For |
| --- | --- | --- |
| Standard RSI(14) | Moderate | Standard swing trades |
| RSI(9) | High | Short-term swings, volatile stocks |
| RSI(21) | Low | Longer swings, fewer false signals |
| Stochastic RSI | Very High | Earlier entries, needs filtering |
| Connors RSI (3,2,100) | Very High | Mean-reversion (2-6 day holds) |

### Data Required
- **Close prices** (only mathematical input)
- Period setting (default 14)
- Minimum history: 250+ daily bars for stable smoothed RSI

---

## Method 3: MACD (Moving Average Convergence Divergence)

### What It Is
A trend-following momentum indicator showing the relationship between two EMAs. Created by Gerald Appel (1970s), histogram added by Thomas Aspray (1986).

### Components
```
MACD Line  = 12-period EMA - 26-period EMA
Signal Line = 9-period EMA of MACD Line
Histogram  = MACD Line - Signal Line
```

### Signals
| Signal | Condition | Interpretation |
| --- | --- | --- |
| Bullish Crossover | MACD crosses above Signal | Buy — upward momentum increasing |
| Bearish Crossover | MACD crosses below Signal | Sell — downward momentum |
| Zero-Line Cross Up | MACD crosses above 0 | Trend turning bullish |
| Zero-Line Cross Down | MACD crosses below 0 | Trend turning bearish |
| Bullish Divergence | Price lower lows, MACD higher lows | Weakening downtrend |
| Histogram Contraction | Bars shrinking | Momentum decelerating, crossover coming |

### Key Insight: Momentum Precedes Price
The histogram reveals momentum changes **before** they appear in MACD crossovers:
- **Positive & growing bars:** Bullish momentum accelerating — hold
- **Positive but shrinking:** Momentum decelerating — tighten stops
- **Zero crossing:** Actual crossover confirmed — act
- **Negative but shrinking:** Bearish momentum fading — watch for long entry

### Alternative Settings
| Style | Fast EMA | Slow EMA | Signal |
| --- | --- | --- | --- |
| Standard Swing | 12 | 26 | 9 |
| Smoother Swing | 19 | 39 | 9 |
| Aggressive | 8 | 17 | 9 |

### Best Combinations
- **MACD + RSI:** RSI oversold + MACD bullish crossover = high-probability entry
- **MACD + Bollinger Squeeze:** MACD direction predicts breakout direction
- **MACD + 50/200 SMA:** Only take MACD signals in the trend direction
- **MACD + Volume:** Above-average volume confirms crossover reliability

### Data Required
- **Close prices** (used to calculate EMAs)
- Minimum history: 35+ periods (26 + 9), recommend 60-100 for stable values

---

## Method 4: Bollinger Bands + Volume Analysis

### Bollinger Bands

#### What It Is
A volatility-based indicator with three lines around a moving average. Created by John Bollinger (1980s). Dynamically expands/contracts based on market volatility.

#### Calculation
```
Middle Band = 20-period SMA of Close
Upper Band  = Middle Band + (2 x 20-period Standard Deviation)
Lower Band  = Middle Band - (2 x 20-period Standard Deviation)
```
~95% of price action falls within the bands (2 standard deviations).

#### Key Signals
| Signal | Condition | Interpretation |
| --- | --- | --- |
| Squeeze | Bands narrow to 6-month low | Explosive move coming |
| Breakout | Price closes outside bands after squeeze | New trend starting |
| Band Walk | Price rides upper/lower band | Strong trend in progress |
| W-Bottom | Two lows near lower band, 2nd inside band | Bullish reversal |
| M-Top | Two highs near upper band, 2nd inside band | Bearish reversal |
| Mean Reversion | Price at extreme band | Return to middle expected |

#### Supplementary Indicators
- **Bandwidth** = (Upper - Lower) / Middle — quantifies squeeze
- **%B** = (Price - Lower) / (Upper - Lower) — position within bands (0=lower, 1=upper)

**Critical rule from John Bollinger:** "There is absolutely nothing about a tag of a band that in and of itself is a signal." Always require confirmation.

### Volume Analysis (OBV / VWAP)

#### On-Balance Volume (OBV)
Created by Joe Granville (1963). Principle: **volume precedes price**.
```
If Close > Previous Close: OBV = Previous OBV + Volume
If Close < Previous Close: OBV = Previous OBV - Volume
If Close = Previous Close: OBV = Previous OBV
```

**Key signals:**
- **OBV rising while price rising:** Bullish confirmation
- **OBV falling while price rising:** Bearish divergence — distribution
- **OBV rising while price falling:** Bullish divergence — accumulation

#### VWAP (Volume Weighted Average Price)
```
VWAP = Cumulative(Typical Price x Volume) / Cumulative(Volume)
Typical Price = (High + Low + Close) / 3
```
- Price above VWAP = bullish bias
- Price below VWAP = bearish bias
- Standard VWAP resets daily — use **Anchored VWAP** for swing timeframes

#### Powerful Combinations
- **Bollinger Squeeze + Volume surge** on breakout = high-probability trade
- **W-Bottom + OBV bullish divergence** = strong reversal signal
- **Band touch + Volume Profile High Volume Node** = confluence support

### Data Required
- **Close prices** (Bollinger Bands SMA + StdDev, OBV)
- **High, Low** (VWAP typical price calculation)
- **Volume** (OBV, VWAP, breakout confirmation)
- Period (default 20), StdDev multiplier (default 2)
- Minimum history: 20+ daily bars (6 months for squeeze detection)

---

## Method 5: Fibonacci Retracement Levels

### What It Is
A method based on the idea that markets retrace predictable portions of a move before continuing. Uses ratios derived from the Fibonacci sequence.

### Key Levels
| Level | Derivation | Significance |
| --- | --- | --- |
| 23.6% | 34/144 | Shallow retracement, strong trend |
| 38.2% | 21/55 | Moderate pullback, healthy trend |
| 50.0% | Not Fibonacci, but widely used | Psychological midpoint |
| 61.8% | 89/144 (Golden Ratio) | Deep retracement, key support |
| 78.6% | sqrt(0.618) | Very deep, institutional level |

### Calculation
For an uptrend (swing low to swing high):
```
Retracement Level = Swing High - (Range x Fib%)
Range = Swing High - Swing Low
```

Example: Stock rallies from $100 to $150 ($50 range):
- 38.2% = $150 - ($50 x 0.382) = **$130.90**
- 61.8% = $150 - ($50 x 0.618) = **$119.10**

### Fibonacci Extensions (Profit Targets)
| Extension | Use |
| --- | --- |
| 127.2% | Conservative profit target |
| 161.8% | Primary target (Golden Ratio) |
| 200.0% | Secondary target |
| 261.8% | Aggressive target |

### Optimal Trade Entry (OTE) Zone
The **61.8% to 78.6%** retracement zone is considered the institutional "sweet spot" for entries. Institutional and algorithmic traders heavily watch this zone.

### Confirmation Checklist
1. Recognizable candlestick reversal pattern at the level
2. Fibonacci level aligns with prior support/resistance
3. Volume is above average at the level
4. Oscillator (RSI) shows oversold/overbought condition
5. Moving average confluence (e.g., 50 EMA at the same price)

### Strengths
- Self-fulfilling: millions of traders watch these levels
- Provides specific, objective price levels for entries, stops, and targets
- Combines excellently with all other methods

### Weaknesses
- Subjective swing point selection
- No guarantee any level will hold
- Cannot be used in isolation

### Data Required
- **High and Low prices** (to identify swing points)
- **Close prices** (for candlestick analysis at levels)
- **Volume** (for confirmation)
- No calculation parameters needed — purely based on price range

---

## Combined Professional Workflow

The most effective swing trading uses multiple methods together:

1. **Trend identification** (Moving Averages): 50/200 SMA determines bullish/bearish regime
2. **Pullback levels** (Fibonacci): Identify where retracement may end
3. **Momentum confirmation** (RSI + MACD): Check oversold + bullish crossover at Fib level
4. **Volatility context** (Bollinger Bands): Confirm pullback reached lower band or squeeze setup
5. **Volume confirmation** (OBV/VWAP): Ensure institutional participation at the reversal

---

## Alpaca API Data Requirements

### What Alpaca Provides
Alpaca's Market Data API returns **raw OHLCV + VWAP + trade_count** data. There are **no built-in technical indicator endpoints** — all indicators must be computed client-side.

### Primary Endpoint: Stock Bars
```python
from alpaca.data import StockHistoricalDataClient
from alpaca.data.requests import StockBarsRequest
from alpaca.data.timeframe import TimeFrame

client = StockHistoricalDataClient(api_key, secret_key)
request = StockBarsRequest(
    symbol_or_symbols=["LMT"],
    timeframe=TimeFrame.Day,
    start=datetime(2016, 1, 1),
    end=datetime(2026, 4, 22),
    adjustment=Adjustment.ALL,  # split + dividend adjusted
)
bars = client.get_stock_bars(request)
df = bars.df  # pandas DataFrame
```

**Fields returned per bar:**
| Field | Used By |
| --- | --- |
| `timestamp` | All methods (time ordering) |
| `open` | Candlestick patterns, gap analysis |
| `high` | Fibonacci swing points, Bollinger context, VWAP |
| `low` | Fibonacci swing points, Bollinger context, VWAP, stops |
| `close` | ALL 5 methods (MAs, RSI, MACD, Bollinger, Fib context) |
| `volume` | OBV, VWAP, volume confirmation for all methods |
| `vwap` | VWAP analysis (Alpaca computes this per-bar) |
| `trade_count` | Liquidity analysis, volume quality assessment |

### Data Mapping: Method to Alpaca API

| Method | Alpaca Endpoint | Timeframe | Fields Used | Min History |
| --- | --- | --- | --- | --- |
| Moving Averages | `get_stock_bars()` | Day | close | 200+ days |
| RSI | `get_stock_bars()` | Day | close | 250+ days |
| MACD | `get_stock_bars()` | Day | close | 60+ days |
| Bollinger Bands | `get_stock_bars()` | Day | close | 120+ days (6mo squeeze) |
| OBV | `get_stock_bars()` | Day | close, volume | 60+ days |
| VWAP | `get_stock_bars()` | Day | high, low, close, volume, vwap | 20+ days |
| Fibonacci | `get_stock_bars()` | Day | high, low, close | 60+ days |

### Additional Useful Endpoints

| Endpoint | Method | Use Case |
| --- | --- | --- |
| `get_stock_bars()` | `StockBarsRequest` with `TimeFrame(4, TimeFrameUnit.Hour)` | 4-hour bars for entry refinement |
| `get_stock_bars()` | `StockBarsRequest` with `TimeFrame.Week` | Weekly bars for higher-timeframe trend confirmation |
| `get_stock_latest_quote()` | `StockLatestQuoteRequest` | Current bid/ask for real-time entry execution |
| `get_stock_snapshot()` | `StockSnapshotRequest` | Quick check: latest trade, daily bar, prev bar |
| `get_option_chain()` | `OptionChainRequest` | Options data with Greeks + IV for volatility analysis |

### Recommended Python Libraries for Computing Indicators
| Library | Indicators | Speed | Notes |
| --- | --- | --- | --- |
| `pandas-ta` | 130+ | Good | Works directly on DataFrames, easy API |
| `ta` | 40+ | Good | Lightweight, pandas-native |
| `TA-Lib` | 200+ | Fastest | C-based, requires separate install |
| Manual (`pandas`/`numpy`) | Any | Varies | Full control, no dependencies |

### Free Tier Constraints
| Constraint | Value |
| --- | --- |
| Rate limit | 200 calls/min |
| Data feed | IEX only (not full SIP) |
| Real-time REST | 15-minute delay |
| Websocket symbols | 30 max |
| Options data | Indicative only (not OPRA) |
| Historical lookback | 7+ years |

### Recommended Query Strategy
For swing trading analysis of the 5 defense stocks:
1. **Daily bars, 1 year:** Primary analysis (MAs, RSI, MACD, Bollinger, Fibonacci)
2. **Daily bars, 10 years:** Long-term trend context, major Fibonacci levels
3. **4-hour bars, 3 months:** Entry timing refinement
4. **Weekly bars, 5 years:** Higher-timeframe trend confirmation
5. **Latest snapshot:** Current price for real-time signal evaluation
6. **Option chain snapshot:** Greeks + IV for volatility context

All of this fits within the 200 calls/min free tier for 5 tickers.

---

## Sources
- Charles Schwab — Swing Trading Strategies, RSI, Bollinger Bands
- Fidelity — MACD, RSI, Bollinger Bands Technical Indicator Guides
- TradingView — Swing Trading Education, Moving Averages, RSI, MACD Documentation
- Zerodha Varsity — Moving Averages, Fibonacci Retracements, Indicators
- Alpaca Markets — API Documentation, SDK Reference
- The Pattern Site — Golden Cross Performance Analysis
- LiteFinance, NetPicks, Bajaj Finserv — Swing Trading Strategies
- Strike.money — OBV, VWAP, Volume Profile, Bollinger Bands Analysis
