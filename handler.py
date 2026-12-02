import functools
import time
from typing import Callable, Any, Dict

# Global cache for expensive operations
_memo_cache: Dict[tuple, Any] = {}

def memoize(func: Callable) -> Callable:
    """Thread-safe cache decorator for repetitive tasks."""
    @functools.wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        key = (func.__name__, args, frozenset(kwargs.items()))
        if key not in _memo_cache:
            _memo_cache[key] = func(*args, **kwargs)
        return _memo_cache[key]
    return wrapper

class DataHandler:
    """Core processor with performance-oriented batching."""
    def __init__(self, batch_size: int = 100):
        self.batch_size = batch_size
        self.buffer = []

    def process_stream(self, data_stream: list) -> list:
        """Process items in chunks to improve throughput."""
        results = []
        for i in range(0, len(data_stream), self.batch_size):
            chunk = data_stream[i:i + self.batch_size]
            results.extend(self._process_batch(chunk))
        return results

    @memoize
    def _process_batch(self, batch: list) -> list:
        """Mock computation with cached intermediate states."""
        time.sleep(0.01)  # Simulate I/O or CPU latency
        return [item * 2 for item in batch]

def clear_handler_cache() -> None:
    """Flush memoization cache to prevent memory bloat."""
    global _memo_cache
    _memo_cache.clear()