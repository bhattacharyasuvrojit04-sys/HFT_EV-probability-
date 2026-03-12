from Config import FEE_RATE, SLIPPAGE_BPS, LATENCY_MS
import time

class Paper_Execution:
    def __init__(self,oms,FEE = 0.001):
        self.oms = oms
        self.fee = FEE
    def execute(self,side,bid,ask,qty):
        if side == 'BUY':
            price = ask

        else:
            price = bid

        fee = price * qty * self.fee

        self.oms.execute(side,price,qty)
        print(f"FILL | {side} {qty} @ {price} | Fee {fee:.4f}")

            


