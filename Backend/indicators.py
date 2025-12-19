import numpy as np

def compute_rsi(prices, period=14):
    if len(prices) < period:
        return 50
    deltas = np.diff(prices)
    gain = np.mean([d for d in deltas if d > 0])
    loss = abs(np.mean([d for d in deltas if d < 0]))
    if loss == 0:
        return 70
    rs = gain / loss
    return 100 - (100 / (1 + rs))

def compute_ema(prices, period=10):
    if len(prices) < period:
        return prices[-1]
    return np.mean(prices[-period:])
