I need to build a token bucket rate limiter in python based on the following requirements:
1. customer_id is encounterd intialize their bucket to full capacity(not zero) so their first req is always allowed.
2 lazy refill logic: do not use a background thread. instead, implement a 'lazy'refill mechanism:
ecery timecheck() is called, calculate the time elapsed sinsce the last req, add the appriate num of the tokens based on the refill_rate. and cap the total tokens at the defined capcity.
3. The check method method:
 if the bucket has>=1 token, allow the req, substract 1 token, and return a Decision wiith retey_after_ms=0.
if the bucket has <1 token deny the request 1 token, deny the req, set allowed=False, and calculate retry_after_ms as the time need to gain 1 full token, converted to milseconds.
4. return structure:
please use a Decision data class with fields allowed (bool), remaining(int), and retry_after_ms(int)