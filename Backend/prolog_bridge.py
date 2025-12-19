from pyswip import Prolog
import os

'''
now i will make a class of prolog which will help to communicate with prolog and fetch the
data from prolog like signal  
'''
class PrologEngine:
    def __init__(self):
        self.prolog = Prolog()
        BASE_DIR = os.path.dirname(os.path.abspath(__file__))
        PROLOG_FILE = os.path.join(BASE_DIR, "trading.pl")

        self.prolog.consult(PROLOG_FILE)
 

    '''
    i have price section in prolog ema section and Rsi section 
    my goal is that i will use python for doing all calculation of ema and RSi 
    and then pass to the prolog and fetch the data 
    '''
    def assert_price(self, index, value):
        self.prolog.assertz(f"price({index}, {value})")

    def assert_ema(self, index, value):
        self.prolog.assertz(f"ema({index}, {value})")

    def assert_rsi(self, index, value):
        self.prolog.assertz(f"rsi({index}, {value})")

    def get_signal(self, index, indicator):
        query_str = f"signal_with_indicator({index}, {indicator}, S, R)"
        q = list(self.prolog.query(query_str))
        if q:
            return q[0]["S"], q[0]["R"]
        return "hold", "No signal"

# Test code (remove or comment out in production)
# test = PrologEngine()
# test.assert_price(1, 105)
# print(test.get_signal(1, 'sr'))