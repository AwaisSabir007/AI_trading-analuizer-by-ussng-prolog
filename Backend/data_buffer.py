class DataBuffer:
    def __init__(self):
        self.prices = []
        self.signals = []

    def add_price(self, new_price):
        self.prices.append(new_price)
        file_name = "data.txt"

    def add_ohlc(self, o, h, l, c): 
        self.ohlc.append({ "Open": o, "High": h, "Low": l, "Close": c })

    def add_signal(self, index, new_price, current_signal, reason):
        if current_signal != "hold":
            if isinstance(reason, bytes):
                reason = reason.decode()
            self.signals.append({
                "index": index,
                "price": new_price,
                "signal": current_signal,
                "reason": reason
            })
          

        