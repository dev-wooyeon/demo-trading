"""
Tests for Bronze Layer Repository
"""
import pytest
from datetime import date
from decimal import Decimal
from pathlib import Path
import shutil

from modules.domain.stock.entities import StockId, StockPrice, DailyStockData
from modules.infrastructure.storage.bronze_repository import BronzeLayerRepository


@pytest.fixture
def temp_bronze_path(tmp_path):
    """Create temporary bronze layer path"""
    bronze_path = tmp_path / "bronze"
    yield str(bronze_path)
    # Cleanup
    if bronze_path.exists():
        shutil.rmtree(bronze_path)


@pytest.fixture
def repository(temp_bronze_path):
    """Create repository instance"""
    return BronzeLayerRepository(base_path=temp_bronze_path)


@pytest.fixture
def sample_daily_data():
    """Create sample daily stock data"""
    stock_id = StockId(ticker="AAPL", market="NASDAQ")
    price = StockPrice(
        open=Decimal("150.0"),
        high=Decimal("155.0"),
        low=Decimal("149.0"),
        close=Decimal("153.0"),
        volume=50000000
    )
    
    return DailyStockData(
        stock_id=stock_id,
        date=date(2024, 1, 15),
        price=price
    )


def test_repository_initialization(temp_bronze_path):
    """Test repository creates base directory"""
    repo = BronzeLayerRepository(base_path=temp_bronze_path)
    assert Path(temp_bronze_path).exists()


def test_save_single_record(repository, sample_daily_data, temp_bronze_path):
    """Test saving a single daily stock data record"""
    repository.save_batch([sample_daily_data])
    
    # Check file was created
    expected_path = (
        Path(temp_bronze_path)
        / "us_stocks"
        / "date=2024-01-15"
        / "ticker=AAPL"
        / "data.parquet"
    )
    
    assert expected_path.exists()


def test_save_multiple_records(repository, temp_bronze_path):
    """Test saving multiple records"""
    stock_id = StockId(ticker="MSFT", market="NASDAQ")
    
    data = []
    for day in range(1, 4):
        price = StockPrice(
            open=Decimal("300.0"),
            high=Decimal("305.0"),
            low=Decimal("299.0"),
            close=Decimal("303.0"),
            volume=30000000
        )
        data.append(DailyStockData(
            stock_id=stock_id,
            date=date(2024, 1, day),
            price=price
        ))
    
    repository.save_batch(data)
    
    # Check multiple partitions created
    for day in range(1, 4):
        expected_path = (
            Path(temp_bronze_path)
            / "us_stocks"
            / f"date=2024-01-0{day}"
            / "ticker=MSFT"
            / "data.parquet"
        )
        assert expected_path.exists()


def test_korean_stock_partition(repository, temp_bronze_path):
    """Test Korean stock goes to kr_stocks partition"""
    stock_id = StockId(ticker="005930", market="KRX")
    price = StockPrice(
        open=Decimal("70000.0"),
        high=Decimal("71000.0"),
        low=Decimal("69000.0"),
        close=Decimal("70500.0"),
        volume=10000000
    )
    
    data = DailyStockData(
        stock_id=stock_id,
        date=date(2024, 1, 15),
        price=price
    )
    
    repository.save_batch([data])
    
    # Check kr_stocks partition
    expected_path = (
        Path(temp_bronze_path)
        / "kr_stocks"
        / "date=2024-01-15"
        / "ticker=005930"
        / "data.parquet"
    )
    
    assert expected_path.exists()


def test_empty_batch(repository):
    """Test saving empty batch does nothing"""
    repository.save_batch([])
    # Should not raise any errors
