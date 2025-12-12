-- ClickHouse Schema Initialization
-- Stock Data Automation + Backtesting System

-- Create database
CREATE DATABASE IF NOT EXISTS stock_data;

USE stock_data;

-- ===== Dimension Tables =====

-- Stock Dimension
CREATE TABLE IF NOT EXISTS dim_stock (
    stock_key UInt32,
    ticker String,
    name String,
    market String,  -- 'KRX', 'NASDAQ', 'NYSE'
    sector String,
    country String  -- 'KR', 'US'
) ENGINE = MergeTree()
ORDER BY stock_key;

-- Date Dimension
CREATE TABLE IF NOT EXISTS dim_date (
    date_key UInt32,
    date Date,
    year UInt16,
    quarter UInt8,
    month UInt8,
    day UInt8,
    day_of_week UInt8,
    is_trading_day UInt8
) ENGINE = MergeTree()
ORDER BY date_key;

-- Market Dimension
CREATE TABLE IF NOT EXISTS dim_market (
    market_key UInt32,
    market_name String,
    country String,
    timezone String,
    trading_hours String
) ENGINE = MergeTree()
ORDER BY market_key;

-- ===== Fact Table =====

-- Stock Price Fact
CREATE TABLE IF NOT EXISTS stock_price_fact (
    date_key UInt32,
    stock_key UInt32,
    open Decimal(18, 4),
    high Decimal(18, 4),
    low Decimal(18, 4),
    close Decimal(18, 4),
    volume UInt64,
    sma_5 Decimal(18, 4),
    sma_20 Decimal(18, 4),
    ema_12 Decimal(18, 4),
    ema_26 Decimal(18, 4),
    rsi_14 Decimal(18, 4),
    created_at DateTime DEFAULT now()
) ENGINE = MergeTree()
PARTITION BY toYYYYMM(toDate(date_key))
ORDER BY (stock_key, date_key);

-- ===== Indexes =====
-- Primary index is automatically created on ORDER BY columns

-- ===== Sample Data for Testing =====
-- Insert sample market data
INSERT INTO dim_market VALUES
    (1, 'KRX', 'KR', 'Asia/Seoul', '09:00-15:30'),
    (2, 'NASDAQ', 'US', 'America/New_York', '09:30-16:00'),
    (3, 'NYSE', 'US', 'America/New_York', '09:30-16:00');
