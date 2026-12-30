import requests

BASE = "https://external-api.kalshi.com/trade-api/v2"
SERIES = "KXHIGHNY"


def get(path, **params):
    r = requests.get(f"{BASE}{path}", params=params, timeout=30)
    r.raise_for_status()
    return r.json()


# 1 + 2. Finished markets and results, all pages
def get_historical_markets():
    markets, cursor = [], ""
    while True:
        data = get("/historical/markets", series_ticker=SERIES, limit=1000, cursor=cursor)
        markets += data["markets"]
        cursor = data.get("cursor")
        if not cursor:
            return markets


# 3. Price history for one finished market
def get_historical_candles(ticker, start_ts, end_ts):
    return get(
        f"/historical/markets/{ticker}/candlesticks",
        start_ts=start_ts, end_ts=end_ts, period_interval=60,
    )["candlesticks"]


# 4. Recently settled markets, all pages
def get_recent_markets():
    markets, cursor = [], ""
    while True:
        data = get("/markets", series_ticker=SERIES, status="settled", limit=1000, cursor=cursor)
        markets += data["markets"]
        cursor = data.get("cursor")
        if not cursor:
            return markets


# 5. Price history for one recent market
def get_recent_candles(ticker, start_ts, end_ts):
    return get(
        f"/series/{SERIES}/markets/{ticker}/candlesticks",
        start_ts=start_ts, end_ts=end_ts, period_interval=60,
    )["candlesticks"]