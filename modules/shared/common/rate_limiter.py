"""
Rate Limiter - Shared Utility
Token Bucket algorithm for API rate limiting
"""
import time
from threading import Lock
from typing import Optional


class RateLimiter:
    """
    Token Bucket Rate Limiter
    
    Args:
        max_requests: Maximum number of requests allowed
        time_window: Time window in seconds
        delay_ms: Minimum delay between requests in milliseconds
    """
    
    def __init__(
        self,
        max_requests: int,
        time_window: int = 86400,  # 24 hours default
        delay_ms: int = 0
    ):
        self.max_requests = max_requests
        self.time_window = time_window
        self.delay_ms = delay_ms
        self.requests = []
        self.lock = Lock()
        self.last_request_time: Optional[float] = None
    
    def acquire(self) -> bool:
        """
        Acquire permission to make a request
        
        Returns:
            bool: True if request is allowed, False otherwise
        """
        with self.lock:
            current_time = time.time()
            
            # Remove requests outside the time window
            self.requests = [
                req_time for req_time in self.requests
                if current_time - req_time < self.time_window
            ]
            
            # Check if we're within rate limit
            if len(self.requests) >= self.max_requests:
                return False
            
            # Apply minimum delay between requests
            if self.delay_ms > 0 and self.last_request_time:
                time_since_last = current_time - self.last_request_time
                required_delay = self.delay_ms / 1000.0
                
                if time_since_last < required_delay:
                    time.sleep(required_delay - time_since_last)
                    current_time = time.time()
            
            # Record this request
            self.requests.append(current_time)
            self.last_request_time = current_time
            
            return True
    
    def wait_if_needed(self) -> None:
        """
        Wait until a request can be made
        Blocks until rate limit allows
        """
        while not self.acquire():
            time.sleep(1)  # Wait 1 second before retrying
    
    def get_remaining_requests(self) -> int:
        """
        Get number of remaining requests in current window
        
        Returns:
            int: Number of requests still available
        """
        with self.lock:
            current_time = time.time()
            self.requests = [
                req_time for req_time in self.requests
                if current_time - req_time < self.time_window
            ]
            return max(0, self.max_requests - len(self.requests))
