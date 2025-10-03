import os
import httpx
from datetime import datetime, timedelta
from typing import Optional, Dict

from dotenv import load_dotenv

from .cache import redis_client

load_dotenv()  # Load environment variables

DEFILLAMA_URL = "https://api.llama.fi/tvl/"

async def get_crypto_price(symbol: str) -> Optional[Dict]:
    cache_key = f'price:{symbol}'
    # First, check cached price and return it if found
    cached_price = await redis_client.get(cache_key)
    if cached_price:
        return cached_price
    # Otherwise pull the latest price, place it in cache then return it
    else:
        latest_price = await get_crypto_price_latest(symbol)
        await redis_client.set(f'price:{symbol}', latest_price, expire=60)
        return latest_price

# Create a function to get the latest price for a currency
async def get_crypto_price_latest(symbol: str) -> Optional[Dict]:
    try:
        async with httpx.AsyncClient() as client:
            url = f"https://api.coingecko.com/api/v3/coins/{symbol}"
            headers = {
                "x-cg-demo-api-key": os.getenv('COINGECKO_API_KEY')
            }
            resp = await client.get(url, headers=headers)
            resp = resp.json()
            return {
                'latest_price': resp['market_data']['current_price']['usd'],
                'price_change_percentage_24h': resp['market_data']['price_change_percentage_24h'],
                'price_change_percentage_7d': resp['market_data']['price_change_percentage_7d'],
                'price_change_percentage_30d': resp['market_data']['price_change_percentage_30d'],
            }
    except Exception as e:
        return None

# Create a function to get historical price information for a currency
async def get_crypto_price_history(symbol: str, days: int = 1) -> Optional[Dict]:
    cache_key = f'price:history:{symbol}:{days}'
    # Try to get cached data if available
    cached_history = await redis_client.get(cache_key)
    if cached_history:
        return cached_history

    try:
        to = int(datetime.now().timestamp())
        from_ = int((datetime.now() - timedelta(days=days)).timestamp())

        url = f"https://api.coingecko.com/api/v3/coins/{symbol}/market_chart/range"
        headers = {
            "x-cg-demo-api-key": os.getenv('COINGECKO_API_KEY')
        }
        params = {
            'vs_currency': 'usd',
            'from': from_,
            'to': to,
        }

        async with httpx.AsyncClient(timeout=10) as client:
            resp = await client.get(url, headers=headers, params=params)
            data = resp.json()

            await redis_client.set(cache_key, data, expire=1800)
            return data

    except Exception as e:
        return None


# Create a function to fetch the current TVL for a given DeFi protocol
async def get_tvl(protocol: str) -> Optional[float]:
    cached = await redis_client.get(f"tvl:{protocol}")
    if cached:
        return cached
    try:
        async with httpx.AsyncClient(timeout=10) as client:
            resp = await client.get(f"{DEFILLAMA_URL}{protocol}")
            resp.raise_for_status()
            data = resp.json()
            await redis_client.set(f"tvl:{protocol}", data, expire=300)
            return data
    except httpx.HTTPError as e:
        print(f"Error fetching TVL for {protocol} - {e}")
        return None
