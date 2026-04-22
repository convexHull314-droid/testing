"""
Fetch historical stock and options data for a given ticker using Alpaca API.
Writes results to CSV files in the HISTORICAL_DEFENSE_DATA/ folder.

Usage: python fetch_defense_history.py <TICKER>
Example: python fetch_defense_history.py LMT
"""

import os
import sys
import csv
from datetime import datetime, timedelta
from pathlib import Path

from dotenv import load_dotenv

# --- GDMS corporate proxy CA cert for SSL ---
ca_cert = Path(os.environ.get("USERPROFILE", "")) / "ClaudeCode" / "ROOTCA-GDMS.crt"
if ca_cert.exists():
    os.environ.setdefault("REQUESTS_CA_BUNDLE", str(ca_cert))
    os.environ.setdefault("SSL_CERT_FILE", str(ca_cert))

# Load .env from script directory
env_path = Path(__file__).resolve().parent / ".env"
load_dotenv(env_path)

from alpaca.data.historical import StockHistoricalDataClient
from alpaca.data.historical.option import OptionHistoricalDataClient
from alpaca.data.requests import (
    StockBarsRequest,
    StockTradesRequest,
    StockQuotesRequest,
    OptionBarsRequest,
    OptionChainRequest,
    OptionSnapshotRequest,
)
from alpaca.data.timeframe import TimeFrame
from alpaca.trading.client import TradingClient


def get_clients():
    api_key = os.environ.get("ALPACA_API_KEY", "")
    secret_key = os.environ.get("ALPACA_SECRET_KEY", "")
    if not api_key or not secret_key or api_key == "your-key-here":
        print("ERROR: Set your Alpaca API keys in .env")
        sys.exit(1)
    stock_client = StockHistoricalDataClient(api_key, secret_key)
    option_client = OptionHistoricalDataClient(api_key, secret_key)
    trading_client = TradingClient(api_key, secret_key, paper=True)
    return stock_client, option_client, trading_client


def fetch_stock_bars(client, ticker, start, end, output_dir):
    """Fetch daily OHLCV bars for the last 10 years."""
    print(f"  [STOCK BARS] Fetching daily bars {start.date()} to {end.date()}...")
    request = StockBarsRequest(
        symbol_or_symbols=ticker,
        timeframe=TimeFrame.Day,
        start=start,
        end=end,
    )
    bars = client.get_stock_bars(request)
    bar_list = bars[ticker]
    print(f"  [STOCK BARS] Received {len(bar_list)} daily bars")

    filepath = output_dir / f"{ticker}_DAILY_BARS.csv"
    with open(filepath, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([
            "date", "open", "high", "low", "close", "volume",
            "trade_count", "vwap"
        ])
        for bar in bar_list:
            writer.writerow([
                bar.timestamp.strftime("%Y-%m-%d"),
                bar.open, bar.high, bar.low, bar.close,
                bar.volume, bar.trade_count, bar.vwap,
            ])
    print(f"  [SAVED] {filepath.name} ({len(bar_list)} rows)")
    return len(bar_list)


def fetch_weekly_bars(client, ticker, start, end, output_dir):
    """Fetch weekly OHLCV bars for the last 10 years."""
    print(f"  [WEEKLY BARS] Fetching weekly bars {start.date()} to {end.date()}...")
    request = StockBarsRequest(
        symbol_or_symbols=ticker,
        timeframe=TimeFrame.Week,
        start=start,
        end=end,
    )
    bars = client.get_stock_bars(request)
    bar_list = bars[ticker]
    print(f"  [WEEKLY BARS] Received {len(bar_list)} weekly bars")

    filepath = output_dir / f"{ticker}_WEEKLY_BARS.csv"
    with open(filepath, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([
            "date", "open", "high", "low", "close", "volume",
            "trade_count", "vwap"
        ])
        for bar in bar_list:
            writer.writerow([
                bar.timestamp.strftime("%Y-%m-%d"),
                bar.open, bar.high, bar.low, bar.close,
                bar.volume, bar.trade_count, bar.vwap,
            ])
    print(f"  [SAVED] {filepath.name} ({len(bar_list)} rows)")
    return len(bar_list)


def fetch_monthly_bars(client, ticker, start, end, output_dir):
    """Fetch monthly OHLCV bars for the last 10 years."""
    print(f"  [MONTHLY BARS] Fetching monthly bars {start.date()} to {end.date()}...")
    request = StockBarsRequest(
        symbol_or_symbols=ticker,
        timeframe=TimeFrame.Month,
        start=start,
        end=end,
    )
    bars = client.get_stock_bars(request)
    bar_list = bars[ticker]
    print(f"  [MONTHLY BARS] Received {len(bar_list)} monthly bars")

    filepath = output_dir / f"{ticker}_MONTHLY_BARS.csv"
    with open(filepath, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([
            "date", "open", "high", "low", "close", "volume",
            "trade_count", "vwap"
        ])
        for bar in bar_list:
            writer.writerow([
                bar.timestamp.strftime("%Y-%m-%d"),
                bar.open, bar.high, bar.low, bar.close,
                bar.volume, bar.trade_count, bar.vwap,
            ])
    print(f"  [SAVED] {filepath.name} ({len(bar_list)} rows)")
    return len(bar_list)


def fetch_option_chain(option_client, ticker, output_dir):
    """Fetch current options chain snapshot for the ticker."""
    print(f"  [OPTIONS] Fetching current options chain for {ticker}...")
    try:
        request = OptionChainRequest(underlying_symbol=ticker)
        chain = option_client.get_option_chain(request)

        if not chain:
            print(f"  [OPTIONS] No options chain data returned for {ticker}")
            return 0

        filepath = output_dir / f"{ticker}_OPTIONS_CHAIN.csv"
        rows = 0
        with open(filepath, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([
                "symbol", "timestamp",
                "latest_quote_ask", "latest_quote_bid",
                "latest_quote_ask_size", "latest_quote_bid_size",
                "latest_trade_price", "latest_trade_size",
                "implied_volatility", "greeks_delta", "greeks_gamma",
                "greeks_theta", "greeks_vega", "greeks_rho",
            ])
            for opt_symbol, snapshot in chain.items():
                greeks = snapshot.greeks if snapshot.greeks else None
                iv = snapshot.implied_volatility if snapshot.implied_volatility else ""
                quote = snapshot.latest_quote if snapshot.latest_quote else None
                trade = snapshot.latest_trade if snapshot.latest_trade else None
                writer.writerow([
                    opt_symbol,
                    trade.timestamp if trade else (quote.timestamp if quote else ""),
                    quote.ask_price if quote else "",
                    quote.bid_price if quote else "",
                    quote.ask_size if quote else "",
                    quote.bid_size if quote else "",
                    trade.price if trade else "",
                    trade.size if trade else "",
                    iv,
                    greeks.delta if greeks else "",
                    greeks.gamma if greeks else "",
                    greeks.theta if greeks else "",
                    greeks.vega if greeks else "",
                    greeks.rho if greeks else "",
                ])
                rows += 1

        print(f"  [SAVED] {filepath.name} ({rows} contracts)")
        return rows
    except Exception as e:
        print(f"  [OPTIONS] Error fetching options chain: {e}")
        return 0


def fetch_option_bars(option_client, trading_client, ticker, output_dir):
    """Fetch historical bars for active option contracts."""
    print(f"  [OPTION BARS] Searching for option contracts for {ticker}...")
    try:
        # Get current option contracts via the trading client
        from alpaca.trading.requests import GetOptionContractsRequest
        req = GetOptionContractsRequest(
            underlying_symbols=[ticker],
            status="active",
        )
        contracts = trading_client.get_option_contracts(req)

        if not contracts or not contracts.option_contracts:
            print(f"  [OPTION BARS] No active option contracts found for {ticker}")
            return 0

        contract_symbols = [c.symbol for c in contracts.option_contracts[:50]]
        print(f"  [OPTION BARS] Found {len(contracts.option_contracts)} contracts, fetching bars for top {len(contract_symbols)}...")

        end = datetime.now()
        start = end - timedelta(days=365)

        request = OptionBarsRequest(
            symbol_or_symbols=contract_symbols,
            timeframe=TimeFrame.Day,
            start=start,
            end=end,
        )
        bars = option_client.get_option_bars(request)

        filepath = output_dir / f"{ticker}_OPTION_BARS.csv"
        rows = 0
        with open(filepath, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([
                "option_symbol", "date", "open", "high", "low",
                "close", "volume", "trade_count", "vwap",
            ])
            bars_dict = bars.dict()
            for symbol, bar_list in bars_dict.items():
                for bar in bar_list:
                    writer.writerow([
                        symbol,
                        bar["timestamp"].strftime("%Y-%m-%d"),
                        bar["open"], bar["high"], bar["low"], bar["close"],
                        bar["volume"], bar["trade_count"], bar["vwap"],
                    ])
                    rows += 1

        print(f"  [SAVED] {filepath.name} ({rows} rows across {len(contract_symbols)} contracts)")
        return rows
    except Exception as e:
        print(f"  [OPTION BARS] Error: {e}")
        return 0


def write_combined_history(ticker, output_dir, daily_count, weekly_count,
                           monthly_count, chain_count, opt_bar_count):
    """Write a summary file combining all data sources."""
    filepath = output_dir / f"{ticker}_HISTORY.csv"
    with open(filepath, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["data_type", "file", "record_count", "fetched_at"])
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        writer.writerow(["daily_bars", f"{ticker}_DAILY_BARS.csv", daily_count, now])
        writer.writerow(["weekly_bars", f"{ticker}_WEEKLY_BARS.csv", weekly_count, now])
        writer.writerow(["monthly_bars", f"{ticker}_MONTHLY_BARS.csv", monthly_count, now])
        writer.writerow(["options_chain", f"{ticker}_OPTIONS_CHAIN.csv", chain_count, now])
        writer.writerow(["option_bars", f"{ticker}_OPTION_BARS.csv", opt_bar_count, now])
    print(f"  [SAVED] {filepath.name} (summary index)")


def main():
    if len(sys.argv) < 2:
        print("Usage: python fetch_defense_history.py <TICKER>")
        print("Example: python fetch_defense_history.py LMT")
        sys.exit(1)

    ticker = sys.argv[1].upper()
    output_dir = Path(__file__).resolve().parent / "HISTORICAL_DEFENSE_DATA"
    output_dir.mkdir(exist_ok=True)

    print("=" * 60)
    print(f"  FETCHING HISTORICAL DATA: {ticker}")
    print("=" * 60)
    print()

    stock_client, option_client, trading_client = get_clients()

    end = datetime.now()
    start = end - timedelta(days=365 * 10)

    # Stock data
    daily = fetch_stock_bars(stock_client, ticker, start, end, output_dir)
    print()
    weekly = fetch_weekly_bars(stock_client, ticker, start, end, output_dir)
    print()
    monthly = fetch_monthly_bars(stock_client, ticker, start, end, output_dir)
    print()

    # Options data
    chain = fetch_option_chain(option_client, ticker, output_dir)
    print()
    opt_bars = fetch_option_bars(option_client, trading_client, ticker, output_dir)
    print()

    # Summary index
    write_combined_history(ticker, output_dir, daily, weekly, monthly, chain, opt_bars)

    print("=" * 60)
    print(f"  COMPLETE: {ticker} -- all files in HISTORICAL_DEFENSE_DATA/")
    print("=" * 60)


if __name__ == "__main__":
    main()
