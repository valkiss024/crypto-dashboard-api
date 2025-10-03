"""
tasks.py
"""
import asyncio

from .services import get_crypto_price, get_tvl, get_crypto_price_history

# Values used for caching
CRYPTO_SYMBOLS = ['bitcoin', 'ethereum', 'litecoin']
PROTOCOLS = ['uniswap', 'aave']
DAYS = [1, 7, 30]

async def poll_prices():
    while True:
        for sym in CRYPTO_SYMBOLS:
            await get_crypto_price(sym)
        await asyncio.sleep(60)  # poll & cache latest every one minute

async def poll_history():
    while True:
        for sym in CRYPTO_SYMBOLS:
            for days in DAYS:
                await get_crypto_price_history(sym, days)
        await asyncio.sleep(1800)

async def poll_tvl():
    while True:
        for protocol in PROTOCOLS:
            await get_tvl(protocol)
        await asyncio.sleep(300)

# Start background task
async def start_background_tasks():
    asyncio.create_task(poll_prices())
    asyncio.create_task(poll_history())
    asyncio.create_task(poll_tvl())
