import asyncio
from Alpha import Alphamodel
import Execution
from feature import FeatureEngine
from Market_data import MarketData
from strategy import MicrostructureStrategy
from Risk import RiskManager
from Execution import Paper_Execution
from OMS import OMS
from Config import QTY

oms = OMS()
execution = Paper_Execution(oms)
features = FeatureEngine()
strategy = MicrostructureStrategy()
risk = RiskManager()
alpha = Alphamodel()

async def on_market_update(bids, asks):
    bid,bid_vol = bids[0]
    ask,ask_vol = asks[0]

    mid = features.mid_price(bid,ask)
    imbalance = features.depth_imbalance(bids,asks)
    micro = features.microprice(bid,ask,bid_vol,ask_vol)
    prob_up = alpha.probability_up(mid,micro,imbalance)

    spread = ask - bid
    gain = spread
    loss = spread
    ev = alpha.expected_value(prob_up,gain,loss)

    signal = 'None'

    if ev > 0 :
        if prob_up > 0.55:
            signal = 'BUY'
        if prob_up < 0.45:
            signal = 'SELL'

    if signal and risk.allow(signal,oms.position, QTY,spread):
        execution.execute(signal,bid,ask,QTY)

    pnl = oms.mark_to_market(mid)

    print(
    f"Bid: {bid:.2f} | Ask: {ask:.2f} | "
    f"Mid: {mid:.2f} | "
    f"Position: {oms.position:.6f} | "
    f"PnL: {pnl:.2f}"
)

async def main():

    md = MarketData()

    await md.connect(on_market_update)


asyncio.run(main())