import os
import requests 
from dotenv import load_dotenv

load_dotenv()
kalshi_url = ("https://external-api.demo.kalshi.co/trade-api/v2/markets")

response = requests.get(kalshi_url, params={"status": "open", "limit": 50})
print(response.status_code)

data = response.json()
print(data.keys())
markets = data["markets"]
print(markets[0])
for market in markets:
    if "mve_collection_ticker" in market:
        continue 

    ticker = market["ticker"]
    name = market["yes_sub_title"]
    yes_price = market["yes_ask_dollar"]
    volume = market["volume_24h_fp"]

    print(f'{ticker} | {name} | yes: ${yes_price} | 24h vol: {volume}')