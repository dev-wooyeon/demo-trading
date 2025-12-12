"""
Example: Collect Stock Data
Demonstrates how to use the Clean Architecture components together
"""
from datetime import date, timedelta

from modules.infrastructure.api.krx_client import KRXApiClient
from modules.infrastructure.api.yfinance_client import YFinanceClient
from modules.infrastructure.storage.bronze_repository import BronzeLayerRepository
from modules.application.data_collection.collect_stock_data import CollectStockDataUseCase


def main():
    """
    Example: Collect stock data for Korean and US stocks
    """
    print("=" * 60)
    print("Stock Data Collection Example")
    print("=" * 60)
    
    # Setup dates
    end_date = date.today()
    start_date = end_date - timedelta(days=7)  # Last 7 days
    
    print(f"\nDate range: {start_date} to {end_date}")
    
    # Initialize infrastructure components
    bronze_repo = BronzeLayerRepository(base_path="data/bronze")
    
    # Example 1: Collect Korean stocks
    print("\n" + "=" * 60)
    print("1. Collecting Korean Stocks (KRX)")
    print("=" * 60)
    
    try:
        krx_client = KRXApiClient()
        kr_use_case = CollectStockDataUseCase(
            api_client=krx_client,
            repository=bronze_repo
        )
        
        # Collect data for 3 Korean stocks
        kr_tickers = ["005930", "000660", "035420"]  # Samsung, SK Hynix, NAVER
        
        kr_results = kr_use_case.execute(
            tickers=kr_tickers,
            start_date=start_date,
            end_date=end_date
        )
        
        print(f"\nKorean Stocks Results:")
        print(f"  Success: {kr_results['success']}")
        print(f"  Failed: {kr_results['failed']}")
        print(f"  Total Records: {kr_results['total_records']}")
        
    except ValueError as e:
        print(f"\nSkipping Korean stocks: {e}")
        print("(KRX_API_KEY not configured)")
    
    # Example 2: Collect US stocks
    print("\n" + "=" * 60)
    print("2. Collecting US Stocks (yfinance)")
    print("=" * 60)
    
    yf_client = YFinanceClient()
    us_use_case = CollectStockDataUseCase(
        api_client=yf_client,
        repository=bronze_repo
    )
    
    # Collect data for 3 US stocks
    us_tickers = ["AAPL", "MSFT", "GOOGL"]
    
    us_results = us_use_case.execute(
        tickers=us_tickers,
        start_date=start_date,
        end_date=end_date
    )
    
    print(f"\nUS Stocks Results:")
    print(f"  Success: {us_results['success']}")
    print(f"  Failed: {us_results['failed']}")
    print(f"  Total Records: {us_results['total_records']}")
    
    # Summary
    print("\n" + "=" * 60)
    print("Collection Complete!")
    print("=" * 60)
    print(f"\nData saved to: data/bronze/")
    print("  - kr_stocks/  (Korean stocks)")
    print("  - us_stocks/  (US stocks)")
    print("\nCheck the partitioned Parquet files in the bronze layer.")


if __name__ == "__main__":
    main()
