from src.main import TokenBucketRateLimiter

def run_demo():
    # 1. Setup the limiter
    limiter = TokenBucketRateLimiter(capacity=100, refill_rate=10)
    customer_id = "stripe-test"

    print(f"--- Starting simulation for {customer_id} ---")
    
    # 2. Define a list of events to simulate
    # Format: (timestamp, number_of_requests)
    events = [
        (0, 60),    # Initial burst
        (2000, 70), # Refill happens, then a new burst
        (7000, 30), # Mid-stream activity
        (17000, 80) # Final test of capacity cap
    ]

    # 3. Loop through and show the results
    for time_ms, num_requests in events:
        print(f"\nTime: {time_ms}ms")
        for i in range(num_requests):
            decision = limiter.check(customer_id, time_ms)
            if not decision.allowed:
                print(f"  Request {i+1}: DENIED (Wait: {decision.retry_after_ms}ms)")
                break # Stop after first denial to keep output clean
        
        print(f"  Status: Bucket remaining: {limiter.buckets[customer_id]}")

if __name__ == "__main__":
    run_demo()