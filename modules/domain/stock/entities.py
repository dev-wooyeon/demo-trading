"""
Stock Entity - Domain Model
Represents a stock with its core business attributes
"""
from dataclasses import dataclass
from datetime import date
from decimal import Decimal
from typing import Optional


@dataclass(frozen=True)
class StockId:
    """Value Object: Stock Identifier"""
    ticker: str
    market: str  # 'KRX', 'NASDAQ', 'NYSE'
    
    def __post_init__(self):
        if not self.ticker:
            raise ValueError("Ticker cannot be empty")
        if self.market not in ['KRX', 'NASDAQ', 'NYSE']:
            raise ValueError(f"Invalid market: {self.market}")


@dataclass(frozen=True)
class StockPrice:
    """Value Object: Stock Price Data"""
    open: Decimal
    high: Decimal
    low: Decimal
    close: Decimal
    volume: int
    
    def __post_init__(self):
        if self.open <= 0 or self.high <= 0 or self.low <= 0 or self.close <= 0:
            raise ValueError("Prices must be positive")
        if self.volume < 0:
            raise ValueError("Volume cannot be negative")
        if self.high < self.low:
            raise ValueError("High price cannot be less than low price")


@dataclass
class Stock:
    """
    Stock Entity - Aggregate Root
    Represents a stock with its trading data
    """
    id: StockId
    name: str
    sector: Optional[str] = None
    
    def __post_init__(self):
        if not self.name:
            raise ValueError("Stock name cannot be empty")
    
    @property
    def ticker(self) -> str:
        return self.id.ticker
    
    @property
    def market(self) -> str:
        return self.id.market


@dataclass
class DailyStockData:
    """
    Daily Stock Data - Entity
    Represents a single day's trading data for a stock
    """
    stock_id: StockId
    date: date
    price: StockPrice
    
    def __post_init__(self):
        if self.date > date.today():
            raise ValueError("Date cannot be in the future")
