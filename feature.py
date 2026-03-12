from collections import deque
import numpy as np

class FeatureEngine:
    def mid_price(self,bid,ask):
        return (bid + ask) / 2

    def microprice(self,bid,ask,bid_size,ask_size):
        total_size = bid_size + ask_size
        if total_size == 0:
            return (bid + ask) / 2
        return (bid * ask_size + ask * bid_size) / total_size
    
    def depth_imbalance(self,bids,asks):
        bid_vol = sum(q for _,q in bids)
        ask_vol = sum(q for _,q in asks)
        total = bid_vol + ask_vol

        if total == 0:
            return 0
        return (bid_vol - ask_vol) / total     

    def trade_flow(self, recent_trades):
        buy_vol = sum(t for side,t in recent_trades if side == 'BUY')
        sell_vol = sum(t for side,t in recent_trades if side == 'SELL')  

        total = buy_vol + sell_vol

        if total == 0:
            return 0
        return (buy_vol - sell_vol) / total
      