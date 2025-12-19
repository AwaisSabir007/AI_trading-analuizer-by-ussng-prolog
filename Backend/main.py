from data_buffer import DataBuffer
from indicators import compute_ema,compute_rsi
from scenarios import generate_price
from prolog_bridge import PrologEngine
import time 

# i will make object of these two class  databuffer and PrologEngine 
engine=PrologEngine()
buffer=DataBuffer()

# now i will take input from user to select the mode

# print(" the 1 method\n ")
# print("Support & Resistance \n ")
# print("RSI \n ")
# print("EMA \n ")
# MODE=input().lower()

MODE = "uptrend"  # user choice
INDICATOR = "sr"  # rsi / ema / sr
price_data=[]
price = 80
index = 1
file_name = "data.txt"
while index<=240:# 96 candel each day of 15 min 
    price = generate_price(price, MODE)
    buffer.add_price(price)

    rsi_val = compute_rsi(buffer.prices)
    ema_val = compute_ema(buffer.prices)

    engine.assert_price(index, price)
    engine.assert_rsi(index, rsi_val)
    engine.assert_ema(index, ema_val)

    signal, reason = engine.get_signal(index, INDICATOR)
    buffer.add_signal(index, price, signal, reason)
    # price_data.append((price)) 
    # with open("data.txt", "w") as file:  # "w" means write mode
    #     for price in price_data:
    #         file.write(str(price) + "," + "\n")
    print(index, price, signal, reason)
    # time.sleep(3)  # simulate real-time data feed
    index += 1

import matplotlib.pyplot as plt

plt.figure(figsize=(12, 6))
plt.plot(buffer.prices, label="Price", color="blue")

# Mark buy signals
buy_x = [s["index"] for s in buffer.signals if s["signal"] == "buy"]
buy_y = [s["price"] for s in buffer.signals if s["signal"] == "buy"]
plt.scatter(buy_x, buy_y, color="green", label="BUY", marker="^", s=100)

# Mark sell signals
sell_x = [s["index"] for s in buffer.signals if s["signal"] == "sell"]
sell_y = [s["price"] for s in buffer.signals if s["signal"] == "sell"]
plt.scatter(sell_x, sell_y, color="red", label="SELL", marker="v", s=100)

plt.title("AI Trading Analyzer — Price Chart")
plt.xlabel("Index")
plt.ylabel("Price")
plt.legend()
plt.grid(True)
plt.show()
