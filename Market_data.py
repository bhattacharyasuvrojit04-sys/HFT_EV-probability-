import asyncio
import websockets
import json

class MarketData:

    def __init__(self, symbol="btcusdt", depth=5):
        self.symbol = symbol
        self.depth = depth

    async def connect(self, callback):

        url = f"wss://stream.binance.com:9443/ws/{self.symbol}@depth5@100ms"

        async with websockets.connect(url) as ws:

            print("Connected to Binance WebSocket")

            async for msg in ws:

                # DEBUG: raw websocket message
                print("RAW MESSAGE:", msg)

                try:
                    data = json.loads(msg)
                except:
                    print("JSON PARSE ERROR")
                    continue

                # Sometimes Binance sends non-book messages
                if "bids" not in data or "asks" not in data:
                    print("Skipping non orderbook message:", data)
                    continue

                bids = data["bids"][:self.depth]
                asks = data["asks"][:self.depth]

                bids = [(float(p), float(q)) for p, q in bids]
                asks = [(float(p), float(q)) for p, q in asks]

                await callback(bids, asks)