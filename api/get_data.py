from datetime import datetime
import time
import pandas as pd

import api_funcs


def to_unix(text):
    return int(datetime.fromisoformat(text).timestamp())


if __name__ == "__main__":
    markets = api_funcs.get_recent_markets()
    print("Markets found:", len(markets))

    df = pd.DataFrame()
    ticker_list = []
    result_list = []
    candle_count_list = []

    for market in markets:   # only 5 while testing
        candles = api_funcs.get_recent_candles(
            market["ticker"],
            to_unix(market["open_time"]),
            to_unix(market["close_time"]),
        )

        ticker_list.append(market["ticker"])
        result_list.append(market["result"])
        candle_count_list.append(len(candles))
        time.sleep(0.2)

    df["ticker"] = ticker_list
    df["result"] = result_list
    df["candle_count"] = candle_count_list
    print(df.head())