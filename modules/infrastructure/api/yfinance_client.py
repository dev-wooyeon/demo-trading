"""
yfinance API Client - Infrastructure Layer
Handles communication with Yahoo Finance API for US stock data
"""
import logging
from datetime import date, datetime
from decimal import Decimal
from typing import List, Optional
import yfinance as yf

from modules.domain.stock.entities import StockId, StockPrice, DailyStockData
from modules.shared.common.rate_limiter import RateLimiter

logger = logging.getLogger(__name__)


class YFinanceClient:
    """
    Yahoo Finance API Client
    Infrastructure implementation for US stock data collection
    """
    
    # 미국 대표 종목 10개
    DEFAULT_TICKERS = [
        "AAPL",   # Apple
        "MSFT",   # Microsoft
        "GOOGL",  # Alphabet (Google)
        "AMZN",   # Amazon
        "NVDA",   # NVIDIA
        "META",   # Meta (Facebook)
        "TSLA",   # Tesla
        "BRK-B",  # Berkshire Hathaway
        "V",      # Visa
        "JNJ",    # Johnson & Johnson
    ]
    
    def __init__(self, delay_ms: int = 500):
        """
        Initialize yfinance Client
        
        Args:
            delay_ms: Delay between requests in milliseconds (default 500ms)
        """
        # Rate limiter: ~2000 requests/hour with 500ms delay
        self.rate_limiter = RateLimiter(
            max_requests=2000,
            time_window=3600,  # 1 hour
            delay_ms=delay_ms
        )
        
        logger.info("YFinanceClient initialized")
    
    def fetch_daily_data(
        self,
        ticker: str,
        start_date: date,
        end_date: date,
        max_retries: int = 3
    ) -> List[DailyStockData]:
        """
        Fetch daily stock data from Yahoo Finance
        
        Args:
            ticker: Stock ticker symbol
            start_date: Start date
            end_date: End date
            max_retries: Maximum retry attempts
        
        Returns:
            List of DailyStockData domain entities
        """
        logger.info(f"Fetching yfinance data for {ticker}: {start_date} to {end_date}")
        
        for attempt in range(max_retries):
            try:
                self.rate_limiter.wait_if_needed()
                
                # Fetch data using yfinance
                stock = yf.Ticker(ticker)
                df = stock.history(
                    start=start_date,
                    end=end_date,
                    interval="1d"
                )
                
                if df.empty:
                    logger.warning(f"No data returned for {ticker}")
                    return []
                
                # Convert to domain entities
                return self._parse_to_domain(df, ticker)
                
            except Exception as e:
                logger.error(f"yfinance request failed (attempt {attempt + 1}): {e}")
                if attempt == max_retries - 1:
                    raise
        
        return []
    
    def _parse_to_domain(
        self,
        df,
        ticker: str
    ) -> List[DailyStockData]:
        """
        Parse yfinance DataFrame to domain entities
        
        Args:
            df: yfinance DataFrame
            ticker: Stock ticker
        
        Returns:
            List of DailyStockData entities
        """
        # Determine market based on ticker
        market = self._determine_market(ticker)
        stock_id = StockId(ticker=ticker, market=market)
        
        result = []
        
        for index, row in df.iterrows():
            try:
                price = StockPrice(
                    open=Decimal(str(row['Open'])),
                    high=Decimal(str(row['High'])),
                    low=Decimal(str(row['Low'])),
                    close=Decimal(str(row['Close'])),
                    volume=int(row['Volume'])
                )
                
                daily_data = DailyStockData(
                    stock_id=stock_id,
                    date=index.date(),
                    price=price
                )
                result.append(daily_data)
                
            except Exception as e:
                logger.warning(f"Skipping invalid row for {ticker} on {index}: {e}")
                continue
        
        logger.info(f"Parsed {len(result)} records for {ticker}")
        return result
    
    def _determine_market(self, ticker: str) -> str:
        """
        Determine market based on ticker characteristics
        
        Args:
            ticker: Stock ticker
        
        Returns:
            Market name ('NASDAQ' or 'NYSE')
        """
        # Simple heuristic: most tech stocks are NASDAQ
        tech_tickers = {'AAPL', 'MSFT', 'GOOGL', 'AMZN', 'NVDA', 'META', 'TSLA'}
        
        if ticker in tech_tickers:
            return 'NASDAQ'
        else:
            return 'NYSE'
