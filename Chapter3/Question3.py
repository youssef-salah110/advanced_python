from functools import lru_cache
import time
@lru_cache(maxsize=None)
def fibonacci(n):
    if n < 2:
        return n
    return fibonacci(n-1) + fibonacci(n-2)
start = time.time()
print(fibonacci(35))  
print("Time:", time.time() - start)
