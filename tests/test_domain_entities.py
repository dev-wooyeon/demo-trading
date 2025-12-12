"""
Tests for Domain Entities
"""
import pytest
from datetime import date
from decimal import Decimal

from modules.domain.stock.entities import (
    StockId, StockPrice, Stock, DailyStockData
)


def test_stock_id_creation():
    """Test StockId value object creation"""
    stock_id = StockId(ticker="AAPL", market="NASDAQ")
    assert stock_id.ticker == "AAPL"
    assert stock_id.market == "NASDAQ"


def test_stock_id_validation():
    """Test StockId validation"""
    with pytest.raises(ValueError):
        StockId(ticker="", market="NASDAQ")
    
    with pytest.raises(ValueError):
        StockId(ticker="AAPL", market="INVALID")


def test_stock_price_creation():
    """Test StockPrice value object creation"""
    price = StockPrice(
        open=Decimal("100.0"),
        high=Decimal("105.0"),
        low=Decimal("99.0"),
        close=Decimal("103.0"),
        volume=1000000
    )
    assert price.open == Decimal("100.0")
    assert price.volume == 1000000


def test_stock_price_validation():
    """Test StockPrice validation"""
    # Negative price
    with pytest.raises(ValueError):
        StockPrice(
            open=Decimal("-100.0"),
            high=Decimal("105.0"),
            low=Decimal("99.0"),
            close=Decimal("103.0"),
            volume=1000000
        )
    
    # High < Low
    with pytest.raises(ValueError):
        StockPrice(
            open=Decimal("100.0"),
            high=Decimal("99.0"),
            low=Decimal("105.0"),
            close=Decimal("103.0"),
            volume=1000000
        )


def test_stock_creation():
    """Test Stock entity creation"""
    stock_id = StockId(ticker="AAPL", market="NASDAQ")
    stock = Stock(id=stock_id, name="Apple Inc.", sector="Technology")
    
    assert stock.ticker == "AAPL"
    assert stock.market == "NASDAQ"
    assert stock.name == "Apple Inc."


def test_daily_stock_data_creation():
    """Test DailyStockData entity creation"""
    stock_id = StockId(ticker="AAPL", market="NASDAQ")
    price = StockPrice(
        open=Decimal("100.0"),
        high=Decimal("105.0"),
        low=Decimal("99.0"),
        close=Decimal("103.0"),
        volume=1000000
    )
    
    daily_data = DailyStockData(
        stock_id=stock_id,
        date=date(2024, 1, 1),
        price=price
    )
    
    assert daily_data.stock_id.ticker == "AAPL"
    assert daily_data.date == date(2024, 1, 1)
    assert daily_data.price.close == Decimal("103.0")


def test_daily_stock_data_future_date_validation():
    """Test that future dates are rejected"""
    from datetime import timedelta
    
    stock_id = StockId(ticker="AAPL", market="NASDAQ")
    price = StockPrice(
        open=Decimal("100.0"),
        high=Decimal("105.0"),
        low=Decimal("99.0"),
        close=Decimal("103.0"),
        volume=1000000
    )
    
    future_date = date.today() + timedelta(days=1)
    
    with pytest.raises(ValueError):
        DailyStockData(
            stock_id=stock_id,
            date=future_date,
            price=price
        )
