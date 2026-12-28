"""Download daily S&P 500 prices and save them as Parquet files."""
import logging
import time
from io import StringIO
from pathlib import Path

import pandas as pd
import requests
import yfinance as yf

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
log = logging.getLogger(__name__)

RAW_DIR = Path("data/raw/prices")   # where the boxes go
START_DATE = "2015-01-01"           # how far back to start
BATCH_SIZE = 50                     # companies per request
PAUSE_SECONDS = 2                   # rest between requests so Yahoo doesn't block us


def get_sp500_tickers():
    """Read the list of S&P 500 companies from Wikipedia."""
    url = "https://en.wikipedia.org/wiki/List_of_S%26P_500_companies"
    html = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=30).text
    table = pd.read_html(StringIO(html))[0]
    # Yahoo writes BRK-B where Wikipedia writes BRK.B
    return table["Symbol"].str.replace(".", "-", regex=False).tolist()


def last_saved_date():
    """Find the newest date we already have, so we only download what's new."""
    if not any(RAW_DIR.rglob("*.parquet")):
        return None
    existing = pd.read_parquet(RAW_DIR, columns=["date"])
    return existing["date"].max()


def download_batch(tickers, start):
    """Download prices for a group of companies and stack them into one table."""
    data = yf.download(tickers, start=start, auto_adjust=True,
                       group_by="ticker", progress=False, threads=True)
    frames = []
    for ticker in tickers:
        if data.empty or ticker not in data.columns.get_level_values(0):
            log.warning("No data for %s", ticker)
            continue
        df = data[ticker].dropna(how="all").reset_index()
        if df.empty:
            continue
        df.columns = [str(c).lower() for c in df.columns]
        df["ticker"] = ticker
        frames.append(df)
    return pd.concat(frames, ignore_index=True) if frames else pd.DataFrame()


def save(df):
    """Save into folders by year and month."""
    df["date"] = pd.to_datetime(df["date"])
    df["year"] = df["date"].dt.year
    df["month"] = df["date"].dt.month
    df.to_parquet(RAW_DIR, partition_cols=["year", "month"], index=False)


def main():
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    tickers = get_sp500_tickers()
    last = last_saved_date()
    start = START_DATE if last is None else (pd.Timestamp(last) + pd.Timedelta(days=1)).strftime("%Y-%m-%d")
    if pd.Timestamp(start) > pd.Timestamp.today().normalize():
        log.info("Already up to date")
        return

    log.info("Downloading %d tickers from %s", len(tickers), start)
    for i in range(0, len(tickers), BATCH_SIZE):
        batch = tickers[i:i + BATCH_SIZE]
        try:
            df = download_batch(batch, start)
            if not df.empty:
                save(df)
                log.info("Saved %d rows for tickers %d to %d", len(df), i + 1, i + len(batch))
        except Exception as err:
            log.error("Batch starting at %d failed: %s", i, err)
        time.sleep(PAUSE_SECONDS)


if __name__ == "__main__":
    main()
