from fastapi import APIRouter, HTTPException, Query, status

from .cache import redis_client
from .models import AssetPriceResponse, AssetPriceHistoryResponse, ProtocolTVLResponse
from .services import get_crypto_price, get_crypto_price_latest, get_tvl, get_crypto_price_history

api_router = APIRouter()  # Instantiate the API router used to structure endpoints for the app

@api_router.get("/prices/{symbol}", response_model=AssetPriceResponse, summary="Get cached price information",
                status_code=status.HTTP_200_OK)
async def get_prices(symbol: str):
    """
    Endpoint used to retrieve cached price data for a given symbol.
    :param symbol: The symbol to get prices for
    :return: Dict, containing the symbol and price data
    """
    price = await get_crypto_price(symbol)
    if not price:
        raise HTTPException(status_code=404, detail=f"No data found for {symbol}")
    return {'symbol': symbol.upper(), 'price': price}

@api_router.get("/prices/{symbol}/latest", response_model=AssetPriceResponse,
                summary="Get latest price information", status_code=status.HTTP_200_OK)
async def get_latest_price(symbol: str):
    """
    Endpoint used to retrieve latest price data for a given symbol.
    :param symbol: The symbol to get prices for
    :return: Dict, containing the symbol and latest price with price_change_percentage
    """
    latest_price = await get_crypto_price_latest(symbol)
    if not latest_price:
        raise HTTPException(status_code=404, detail=f"Latest price not available for {symbol}")
    return {'symbol': symbol.upper(), 'latest_price': latest_price}

@api_router.get("/prices/{symbol}/history", response_model=AssetPriceHistoryResponse,
                summary="Get historical price information", status_code=status.HTTP_200_OK)
async def price_history(symbol: str, days: int = Query(1, ge=1, le=90,
                                                       description="The number of days of historical price data to "
                                                                   "fetch")):
    """
    Endpoint used to retrieve historical price information about cryptocurrencies.
    :param symbol: The symbol to get historical data for
    :param days: The number of days of historical price data to fetch
    :return: Dict, containing the symbol, range and historical price data with timestamps
    """
    data = await get_crypto_price_history(symbol, days)
    if not data:
        raise HTTPException(status_code=404, detail=f"Price history not available for {symbol}")
    return {"symbol": symbol.upper(), "range_days": days, "prices": data}

@api_router.get("/tvl/{protocol}/health", response_model=ProtocolTVLResponse, summary="Get TVL data for protocol",
                status_code=status.HTTP_200_OK)
async def get_protocol_tvl(protocol: str):
    """
    Endpoint to fetch the current TVL for a given protocol.
    :param protocol: The protocol to get TVL for
    :return: Dict, containing the protocol and TVL data
    """
    tvl = await get_tvl(protocol)
    if tvl is None:
        raise HTTPException(status_code=404, detail="TVL not available")
    return {"protocol": protocol, "tvl": tvl}


@api_router.get("/debug/redis")
async def debug_redis():
    """
    Endpoint used to validated & test redis caching
    :return: Dict, keys & values stored in cache
    """
    if redis_client.client is None:
        raise HTTPException(status_code=500, detail="Redis not connected")

    keys = await redis_client.client.keys("*")
    values = {}
    for key in keys:
        values[key] = await redis_client.get(key)

    return {"keys": keys, "data": values}
