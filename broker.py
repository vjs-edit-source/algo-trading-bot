from alpaca.trading.client import TradingClient
from alpaca.trading.requests import MarketOrderRequest, TakeProfitRequest, StopLossRequest
from alpaca.trading.enums import OrderSide, TimeInForce
import config

class AlpacaBroker:
    def __init__(self):
        self.client = TradingClient(
            config.ALPACA_API_KEY, 
            config.ALPACA_SECRET_KEY, 
            paper=config.PAPER_TRADING
        )

    def get_account(self):
        return self.client.get_account()

    def get_position(self, symbol):
        try:
            return self.client.get_open_position(symbol)
        except Exception:
            return None # No position

    def place_market_order(self, symbol, qty, side: OrderSide):
        try:
            order_data = MarketOrderRequest(
                symbol=symbol,
                qty=qty,
                side=side,
                time_in_force=TimeInForce.GTC
            )
            order = self.client.submit_order(order_data=order_data)
            print(f"[{symbol}] Successfully placed {side.value} order for {qty} shares.")
            return order
        except Exception as e:
            print(f"[{symbol}] Failed to place order: {e}")
            return None

    def place_bracket_order(self, symbol, qty, side: OrderSide, take_profit_price: float, stop_loss_price: float):
        try:
            order_data = MarketOrderRequest(
                symbol=symbol,
                qty=qty,
                side=side,
                time_in_force=TimeInForce.GTC,
                take_profit=TakeProfitRequest(limit_price=round(take_profit_price, 2)),
                stop_loss=StopLossRequest(stop_price=round(stop_loss_price, 2))
            )
            order = self.client.submit_order(order_data=order_data)
            print(f"[{symbol}] Bracket Order placed: {side.value} {qty} shares. TP: ${take_profit_price:.2f}, SL: ${stop_loss_price:.2f}")
            return order
        except Exception as e:
            print(f"[{symbol}] Failed to place bracket order: {e}")
            return None
