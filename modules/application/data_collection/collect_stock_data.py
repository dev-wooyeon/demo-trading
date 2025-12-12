"""
Collect Stock Data Use Case - Application Layer
Orchestrates stock data collection and persistence
"""
import logging
from datetime import date
from typing import List

from modules.domain.stock.entities import DailyStockData
from modules.domain.stock.repositories import IDailyStockDataRepository
from modules.infrastructure.api.krx_client import KRXApiClient

logger = logging.getLogger(__name__)


class CollectStockDataUseCase:
    """
    Use Case: Collect stock data from external API and save to repository
    
    This follows the Application Service pattern in Clean Architecture:
    - Orchestrates domain objects and infrastructure services
    - Contains no business logic (that's in domain)
    - Coordinates the workflow
    """
    
    def __init__(
        self,
        api_client: KRXApiClient,
        repository: IDailyStockDataRepository
    ):
        """
        Initialize use case with dependencies
        
        Args:
            api_client: Infrastructure API client
            repository: Domain repository interface (DI)
        """
        self.api_client = api_client
        self.repository = repository
    
    def execute(
        self,
        tickers: List[str],
        start_date: date,
        end_date: date
    ) -> dict:
        """
        Execute the use case
        
        Args:
            tickers: List of stock tickers to collect
            start_date: Start date
            end_date: End date
        
        Returns:
            Dictionary with collection results
        """
        logger.info(f"Collecting data for {len(tickers)} tickers")
        
        results = {
            "success": [],
            "failed": [],
            "total_records": 0
        }
        
        for ticker in tickers:
            try:
                # Fetch data from API (infrastructure)
                daily_data = self.api_client.fetch_daily_data(
                    ticker,
                    start_date,
                    end_date
                )
                
                if daily_data:
                    # Save to repository (domain interface)
                    self.repository.save_batch(daily_data)
                    
                    results["success"].append(ticker)
                    results["total_records"] += len(daily_data)
                    
                    logger.info(f"Collected {len(daily_data)} records for {ticker}")
                else:
                    results["failed"].append(ticker)
                    logger.warning(f"No data collected for {ticker}")
                    
            except Exception as e:
                logger.error(f"Failed to collect data for {ticker}: {e}")
                results["failed"].append(ticker)
        
        logger.info(
            f"Collection complete: {len(results['success'])} success, "
            f"{len(results['failed'])} failed, "
            f"{results['total_records']} total records"
        )
        
        return results
