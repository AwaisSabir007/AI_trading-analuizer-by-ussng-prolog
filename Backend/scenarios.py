import random

def generate_price(prev_close,node):
    if node=="uptrend":
        return prev_close+random.uniform(-4,6) # best way to generate random float number between -3 to 4
    elif node=="downtrend":
        return prev_close-random.uniform(-6,4) # best way to generate random float number between -4 to 3
    elif node=="sideways":
        return prev_close+random.uniform(-2,2)
    else:
        return prev_close+random.uniform(-1,1)
    

    # OHLC generation 
    open=prev_close
    high = max(open_, close) + random.uniform(0.2, 1.0)
    low = min(open_, close) - random.uniform(0.2, 1.0)

    return open, high, low, close