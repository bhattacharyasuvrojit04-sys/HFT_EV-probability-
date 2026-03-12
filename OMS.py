class OMS:
    def __init__(self):
        self.position = 0
        self.cash = 0
        self.trades = []

    def execute(self,side,price,qty):
        if side == 'BUY':
            self.position += qty
            self.cash -= price * qty

        else:
            self.position -= qty
            self.cash += price * qty

        self.trades.append((side,price,qty))

    def mark_to_market(self,mid):
        return self.cash + self.position * mid

