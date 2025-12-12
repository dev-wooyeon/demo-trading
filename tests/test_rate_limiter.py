"""
Tests for Rate Limiter
"""
import time
import pytest
from modules.shared.common.rate_limiter import RateLimiter


def test_rate_limiter_basic():
    """Test basic rate limiting functionality"""
    limiter = RateLimiter(max_requests=5, time_window=1)
    
    # Should allow 5 requests
    for _ in range(5):
        assert limiter.acquire() is True
    
    # 6th request should be denied
    assert limiter.acquire() is False


def test_rate_limiter_time_window():
    """Test that requests expire after time window"""
    limiter = RateLimiter(max_requests=2, time_window=1)
    
    # Use up quota
    assert limiter.acquire() is True
    assert limiter.acquire() is True
    assert limiter.acquire() is False
    
    # Wait for time window to expire
    time.sleep(1.1)
    
    # Should allow requests again
    assert limiter.acquire() is True


def test_rate_limiter_delay():
    """Test minimum delay between requests"""
    limiter = RateLimiter(max_requests=10, delay_ms=100)
    
    start_time = time.time()
    limiter.acquire()
    limiter.acquire()
    elapsed = time.time() - start_time
    
    # Should have at least 100ms delay
    assert elapsed >= 0.1


def test_rate_limiter_remaining():
    """Test getting remaining requests"""
    limiter = RateLimiter(max_requests=5, time_window=10)
    
    assert limiter.get_remaining_requests() == 5
    
    limiter.acquire()
    assert limiter.get_remaining_requests() == 4
    
    limiter.acquire()
    limiter.acquire()
    assert limiter.get_remaining_requests() == 2
