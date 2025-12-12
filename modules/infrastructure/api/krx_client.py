"""
KRX API Client - Infrastructure Layer
Handles communication with KRX Public Data API
"""
import os
import logging
from datetime import date, datetime
from decimal import Decimal
from typing import Optional, List
import requests
from dotenv import load_dotenv

from modules.domain.stock.entities import StockId, StockPrice, DailyStockData
from modules.shared.common.rate_limiter import RateLimiter

load_dotenv()
logger = logging.getLogger(__name__)


class KRXApiClient:
    """
    KRX Public Data API Client
    Infrastructure implementation for Korean stock data collection
    """
    
    # KRX 대표 종목 10개
    DEFAULT_TICKERS = [
        "005930",  # 삼성전자
        "000660",  # SK하이닉스
        "035420",  # NAVER
        "051910",  # LG화학
        "035720",  # 카카오
        "005380",  # 현대차
        "006400",  # 삼성SDI
        "000270",  # 기아
        "068270",  # 셀트리온
        "207940",  # 삼성바이오로직스
    ]
    
    def __init__(self, api_key: Optional[str] = None):
        """
        Initialize KRX API Client
        
        Args:
            api_key: KRX API key (reads from env if not provided)
        """
        self.api_key = api_key or os.getenv("KRX_API_KEY")
        if not self.api_key:
            raise ValueError("KRX_API_KEY not found")
        
        # Rate limiter: 10,000 requests/day
        self.rate_limiter = RateLimiter(
            max_requests=10000,
            time_window=86400,
            delay_ms=100
        )
        
        self.base_url = "https://apis.data.go.kr/1160100/service/GetStockSecuritiesInfoService"
        logger.info("KRXApiClient initialized")
    
    def fetch_daily_data(
        self,
        ticker: str,
        start_date: date,
        end_date: date,
        max_retries: int = 3
    ) -> List[DailyStockData]:
        """
        Fetch daily stock data from KRX API
        
        Args:
            ticker: Stock ticker code
            start_date: Start date
            end_date: End date
            max_retries: Maximum retry attempts
        
        Returns:
            List of DailyStockData domain entities
        """
        logger.info(f"Fetching KRX data for {ticker}: {start_date} to {end_date}")
        
        for attempt in range(max_retries):
            try:
                self.rate_limiter.wait_if_needed()
                
                params = {
                    "serviceKey": self.api_key,
                    "numOfRows": 1000,
                    "pageNo": 1,
                    "resultType": "json",
                    "basDt": end_date.strftime("%Y%m%d"),
                    "crno": ticker,
                }
                
                response = requests.get(
                    f"{self.base_url}/getStockPriceInfo",
                    params=params,
                    timeout=30
                )
                response.raise_for_status()
                
                data = response.json()
                return self._parse_to_domain(data, ticker, start_date, end_date)
                
            except requests.exceptions.RequestException as e:
                logger.error(f"API request failed (attempt {attempt + 1}): {e}")
                if attempt == max_retries - 1:
                    raise
        
        return []
    
    def _parse_to_domain(
        self,
        api_response: dict,
        ticker: str,
        start_date: date,
        end_date: date
    ) -> List[DailyStockData]:
        """
        Parse API response to domain entities
        
        Args:
            api_response: Raw API response
            ticker: Stock ticker
            start_date: Start date
            end_date: End date
        
        Returns:
            List of DailyStockData entities
        """
        # TODO: Implement actual KRX API response parsing
        # Placeholder: Generate mock domain entities
        
        stock_id = StockId(ticker=ticker, market="KRX")
        result = []
        
        current_date = start_date
        while current_date <= end_date:
            price = StockPrice(
                open=Decimal("70000.0"),
                high=Decimal("71000.0"),
                low=Decimal("69000.0"),
                close=Decimal("70500.0"),
                volume=10000000
            )
            
            daily_data = DailyStockData(
                stock_id=stock_id,
                date=current_date,
                price=price
            )
            result.append(daily_data)
            
            current_date = date.fromordinal(current_date.toordinal() + 1)
        
        return result
