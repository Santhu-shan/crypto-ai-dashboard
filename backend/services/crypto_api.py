import requests

def get_prices():

    url="https://api.coingecko.com/api/v3/coins/bitcoin/market_chart?vs_currency=usd&days=30"

    data=requests.get(url).json()

    prices=[p[1] for p in data["prices"]]

    return prices


def get_candles():

    url="https://api.coingecko.com/api/v3/coins/bitcoin/ohlc?vs_currency=usd&days=30"

    data=requests.get(url).json()

    candles=[]

    for c in data:

        candles.append({
            "time": int(c[0]/1000),
            "open": c[1],
            "high": c[2],
            "low": c[3],
            "close": c[4]
        })

    return candles