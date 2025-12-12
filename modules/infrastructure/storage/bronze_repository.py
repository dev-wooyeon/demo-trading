"""
Bronze Layer Repository - Infrastructure Implementation
Stores raw stock data in Parquet format (Bronze Layer)
"""
import logging
from datetime import date
from pathlib import Path
from typing import List
import pandas as pd

from modules.domain.stock.entities import DailyStockData, StockId
from modules.domain.stock.repositories import IDailyStockDataRepository

logger = logging.getLogger(__name__)


class BronzeLayerRepository(IDailyStockDataRepository):
    """
    Bronze Layer Repository Implementation
    Stores raw data in Parquet files following data lake pattern
    
    Directory structure:
    bronze/
    ├── kr_stocks/
    │   └── date=YYYY-MM-DD/
    │       └── ticker=XXX/
    │           └── data.parquet
    """
    
    def __init__(self, base_path: str = "data/bronze"):
        """
        Initialize Bronze Layer Repository
        
        Args:
            base_path: Base path for bronze layer storage
        """
        self.base_path = Path(base_path)
        self.base_path.mkdir(parents=True, exist_ok=True)
        logger.info(f"BronzeLayerRepository initialized at {self.base_path}")
    
    def save_batch(self, data: List[DailyStockData]) -> None:
        """
        Save batch of daily stock data to Bronze Layer
        
        Args:
            data: List of DailyStockData entities
        """
        if not data:
            return
        
        # Group by stock and date for partitioning
        grouped = {}
        for item in data:
            key = (item.stock_id.ticker, item.stock_id.market, item.date)
            if key not in grouped:
                grouped[key] = []
            grouped[key].append(item)
        
        # Save each partition
        for (ticker, market, data_date), items in grouped.items():
            self._save_partition(ticker, market, data_date, items)
    
    def _save_partition(
        self,
        ticker: str,
        market: str,
        data_date: date,
        items: List[DailyStockData]
    ) -> None:
        """
        Save a single partition to Parquet
        
        Args:
            ticker: Stock ticker
            market: Market name
            data_date: Date of data
            items: List of daily data items
        """
        # Determine market folder
        market_folder = "kr_stocks" if market == "KRX" else "us_stocks"
        
        # Create partition path
        partition_path = (
            self.base_path
            / market_folder
            / f"date={data_date.strftime('%Y-%m-%d')}"
            / f"ticker={ticker}"
        )
        partition_path.mkdir(parents=True, exist_ok=True)
        
        # Convert domain entities to DataFrame
        records = []
        for item in items:
            records.append({
                "ticker": item.stock_id.ticker,
                "market": item.stock_id.market,
                "date": item.date,
                "open": float(item.price.open),
                "high": float(item.price.high),
                "low": float(item.price.low),
                "close": float(item.price.close),
                "volume": item.price.volume,
            })
        
        df = pd.DataFrame(records)
        
        # Save to Parquet
        file_path = partition_path / "data.parquet"
        df.to_parquet(file_path, index=False, engine='pyarrow')
        
        logger.info(f"Saved {len(records)} records to {file_path}")
    
    def find_by_stock_and_date_range(
        self,
        stock_id: StockId,
        start_date: date,
        end_date: date
    ) -> List[DailyStockData]:
        """
        Find daily data for a stock within date range
        
        Args:
            stock_id: Stock identifier
            start_date: Start date
            end_date: End date
        
        Returns:
            List of DailyStockData entities
        """
        # TODO: Implement reading from Parquet partitions
        # This would scan the partition directories and read matching files
        raise NotImplementedError("Read operation not yet implemented")
