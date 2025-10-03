from typing import List

from pydantic import BaseModel, Field


class LatestPrice(BaseModel):
    latest_price: float = Field(..., description="The most recent price of the asset")
    price_change_percentage_24h: float = Field(..., description="Price change in the last 24 hours in %")
    price_change_percentage_7d: float = Field(..., description="Price change in the last 7 days in %")
    price_change_percentage_30d: float = Field(..., description="Price change in the last 30 days in %")

class AssetPriceResponse(BaseModel):
    symbol: str = Field(..., description="The symbol or name of the cryptocurrency")
    latest_price: LatestPrice

class PricePoint(BaseModel):
    timestamp: int = Field(..., description="Unix timestamp in milliseconds")
    price: float = Field(..., description="Price at the given timestamp")

class PricesData(BaseModel):
    prices: List[List[float]] = Field(..., description="List of price points as [timestamp, price] pairs")

class AssetPriceHistoryResponse(BaseModel):
    symbol: str = Field(..., description="The symbol or name of the cryptocurrency")
    range_days: int = Field(..., description="The number of days for the price history")
    prices: PricesData = Field(..., description="List of price points as [timestamp, price] pairs")

class ProtocolTVLResponse(BaseModel):
    protocol: str = Field(..., description="The name of the DeFi protocol")
    tvl: float = Field(..., description="Total Value Locked in USD")