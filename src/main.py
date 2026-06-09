import math
from src.types import Decision

class TokenBucketRateLimiter:
    def __init__(self, capacity: int, refill_rate: float):
        self.capacity = capacity
        self.refill_rate = refill_rate  # tokens per second
        self.buckets = {}
        self.last_refill = {}

    def _refill(self, customer_id: str, current_time_ms: int):
        """Refills the bucket lazily based on elapsed time."""
        # Calculate time passed since last request
        elapsed_ms = current_time_ms - self.last_refill.get(customer_id, current_time_ms)
        tokens_to_add = (elapsed_ms / 1000.0) * self.refill_rate
        
        # Calculate new total and apply the cap to prevent infinite growth
        new_total = self.buckets.get(customer_id, float(self.capacity)) + tokens_to_add
        self.buckets[customer_id] = min(float(self.capacity), new_total)
        self.last_refill[customer_id] = current_time_ms

    def check(self, customer_id: str, current_time_ms: int) -> Decision:
        # 1. Initialization: Start at capacity to fix the 'first-request' block
        if customer_id not in self.buckets:
            self.buckets[customer_id] = float(self.capacity)
            self.last_refill[customer_id] = current_time_ms
        
        # 2. Refill tokens
        self._refill(customer_id, current_time_ms)
        
        # 3. Decision Logic
        current = self.buckets[customer_id]
        if current >= 1.0:
            self.buckets[customer_id] -= 1.0
            return Decision(
                allowed=True, 
                remaining=int(self.buckets[customer_id]), 
                retry_after_ms=0
            )
        else:
            # 4. Denial: Calculate wait time in ms
            tokens_needed = 1.0 - current
            wait_seconds = tokens_needed / self.refill_rate
            return Decision(
                allowed=False, 
                remaining=0, 
                retry_after_ms=int(math.ceil(wait_seconds * 1000))
            )