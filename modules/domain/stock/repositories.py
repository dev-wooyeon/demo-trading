"""
Stock Repository Interface - Domain Layer
Defines the contract for stock data persistence (Dependency Inversion)
"""
from abc import ABC, abstractmethod
from datetime import date
from typing import List, Optional

from modules.domain.stock.entities import Stock, StockId, DailyStockData


class IStockRepository(ABC):
    """
    Repository interface for Stock aggregate
    Infrastructure layer will implement this
    """
    
    @abstractmethod
    def save(self, stock: Stock) -> None:
        """Save or update a stock"""
        pass
    
    @abstractmethod
    def find_by_id(self, stock_id: StockId) -> Optional[Stock]:
        """Find stock by ID"""
        pass
    
    @abstractmethod
    def find_all(self) -> List[Stock]:
        """Get all stocks"""
        pass


class IDailyStockDataRepository(ABC):
    """
    Repository interface for DailyStockData
    """
    
    @abstractmethod
    def save_batch(self, data: List[DailyStockData]) -> None:
        """Save multiple daily stock data records"""
        pass
    
    @abstractmethod
    def find_by_stock_and_date_range(
        self,
        stock_id: StockId,
        start_date: date,
        end_date: date
    ) -> List[DailyStockData]:
        """Find daily data for a stock within date range"""
        pass
