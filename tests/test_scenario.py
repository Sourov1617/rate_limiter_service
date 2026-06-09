from src.main import TokenBucketRateLimiter

def run_test():
    # Setup: 100 capacity, 10 tokens per second
    limiter = TokenBucketRateLimiter(capacity=100, refill_rate=10)
    
    # 1. T=0ms: First request should be allowed (Start full)
    d1 = limiter.check("stripe-test", 0)
    assert d1.allowed == True and d1.remaining == 99
    
    # 2. T=0ms: 59 more requests (Total 60)
    for _ in range(59):
        limiter.check("stripe-test", 0)
    
    # Bucket should now have 40
    assert limiter.buckets["stripe-test"] == 40
    
    # 3. T=2000ms: Refill should happen
    # 2 seconds * 10/sec = 20 tokens. Total 40 + 20 = 60.
    d2 = limiter.check("stripe-test", 2000)
    assert limiter.buckets["stripe-test"] == 59 # 60 - 1 used
    
    print("Test passed! The bucket logic works correctly.")

if __name__ == "__main__":
    run_test()