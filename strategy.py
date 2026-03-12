class MicrostructureStrategy: #NOT REQUIRED FOR ENGINE, JUST FOR STRATEGY
    def __init__(self):
        self.buy_threshold = 0.6
        self.sell_threshold = 0.4


    def generate_signal(self, imbalance):
        if imbalance > self.buy_threshold:
            return 'BUY'
        elif imbalance < self.sell_threshold:
            return 'SELL'
        
        return None