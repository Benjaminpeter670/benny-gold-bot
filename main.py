import MetaTrader5 as mt5
import time
import os

LOGIN = int(os.getenv("MT5_LOGIN", "18037060"))
PASSWORD = os.getenv("MT5_PASSWORD", "")
SERVER = os.getenv("MT5_SERVER", "Headway-Real")
SYMBOL = "XAUUSD"
LOT = 0.01

def start():
    if not mt5.initialize(login=LOGIN, password=PASSWORD, server=SERVER):
        print("MT5 login fail:", mt5.last_error())
        return False
    print("MT5 connected!")
    print(mt5.account_info())
    return True

def get_price():
    tick = mt5.symbol_info_tick(SYMBOL)
    return tick.bid, tick.ask

if __name__ == "__main__":
    if start():
        print("Price:", get_price())
        print("Bot ready.")
        while True:
            time.sleep(60)
