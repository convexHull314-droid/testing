"""
Alpaca API - Hello World
A simple script that connects to the Alpaca paper trading API,
queries account info and a stock snapshot, and prints the results.
"""

import os
import sys
from datetime import datetime
from pathlib import Path

from dotenv import load_dotenv
from alpaca.trading.client import TradingClient
from alpaca.data.historical import StockHistoricalDataClient
from alpaca.data.requests import StockLatestQuoteRequest


def main():
    # --- Load .env file from the script's directory ---
    env_path = Path(__file__).resolve().parent / ".env"

    # --- GDMS corporate proxy CA cert for SSL ---
    ca_cert = Path(os.environ.get("USERPROFILE", "")) / "ClaudeCode" / "ROOTCA-GDMS.crt"
    if ca_cert.exists():
        os.environ.setdefault("REQUESTS_CA_BUNDLE", str(ca_cert))
        os.environ.setdefault("SSL_CERT_FILE", str(ca_cert))
    load_dotenv(env_path)

    api_key = os.environ.get("ALPACA_API_KEY", "")
    secret_key = os.environ.get("ALPACA_SECRET_KEY", "")

    if not api_key or not secret_key or api_key == "your-key-here":
        print("ERROR: Set your Alpaca API keys in the .env file.")
        print(f"  Edit: {env_path}")
        print()
        print("  ALPACA_API_KEY=your-key-here")
        print("  ALPACA_SECRET_KEY=your-secret-here")
        print()
        print("Get free keys at: https://app.alpaca.markets/signup")
        sys.exit(1)

    # Use paper trading (set to False for live)
    paper = True

    # --- 1. Query Account Info ---
    print("=" * 60)
    print("  ALPACA API - HELLO WORLD")
    print("=" * 60)
    print()

    print("[QUERY] Connecting to Alpaca Paper Trading API...")
    print("[QUERY] Fetching account information...")
    print()

    trading_client = TradingClient(api_key, secret_key, paper=paper)
    account = trading_client.get_account()

    print("[RESULT] Account Info:")
    print(f"  Account ID:     {account.id}")
    print(f"  Status:         {account.status}")
    print(f"  Cash:           ${float(account.cash):,.2f}")
    print(f"  Portfolio Value: ${float(account.portfolio_value):,.2f}")
    print(f"  Buying Power:   ${float(account.buying_power):,.2f}")
    print(f"  Day Trades:     {account.daytrade_count}")
    print()

    # --- 2. Query a Stock Snapshot ---
    symbol = "AAPL"
    print("-" * 60)
    print(f"[QUERY] Fetching latest quote for {symbol}...")
    print()

    data_client = StockHistoricalDataClient(api_key, secret_key)
    request = StockLatestQuoteRequest(symbol_or_symbols=[symbol])
    quotes = data_client.get_stock_latest_quote(request)

    quote = quotes[symbol]
    print(f"[RESULT] Latest Quote for {symbol}:")
    print(f"  Ask Price:  ${quote.ask_price:,.2f}")
    print(f"  Ask Size:   {quote.ask_size}")
    print(f"  Bid Price:  ${quote.bid_price:,.2f}")
    print(f"  Bid Size:   {quote.bid_size}")
    print(f"  Timestamp:  {quote.timestamp}")
    print()

    # --- 3. Query Multiple Stocks ---
    symbols = ["MSFT", "GOOGL", "AMZN"]
    print("-" * 60)
    print(f"[QUERY] Fetching latest quotes for {', '.join(symbols)}...")
    print()

    request = StockLatestQuoteRequest(symbol_or_symbols=symbols)
    quotes = data_client.get_stock_latest_quote(request)

    print("[RESULT] Latest Quotes:")
    for sym in symbols:
        q = quotes[sym]
        mid = (q.ask_price + q.bid_price) / 2
        print(f"  {sym:6s}  Bid: ${q.bid_price:>10,.2f}  Ask: ${q.ask_price:>10,.2f}  Mid: ${mid:>10,.2f}")
    print()

    # --- Done ---
    print("=" * 60)
    print(f"  Hello World complete! Queried at {datetime.now():%Y-%m-%d %H:%M:%S}")
    print("=" * 60)


if __name__ == "__main__":
    main()
