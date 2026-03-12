from scipy import signal


class RiskManager:
    def __init__(self):
        self.max_position = 0.05
        self.max_spread = 3

    def allow(self,signal,position,qty,spread):
        if spread > self.max_spread:
            return False
       
        if signal == 'BUY' and position + qty > self.max_position:
            return False
        if signal == 'SELL' and position - qty < -self.max_position:
            return False
        return True