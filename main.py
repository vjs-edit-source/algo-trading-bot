import time
from broker import AlpacaBroker
from data_fetcher import DataFetcher
from strategy import MacdRsiStrategy
from sentiment_analyzer import SentimentAnalyzer
import config
from alpaca.trading.enums import OrderSide

def main():
    print("--- Starting Advanced Algo Trading Robot (Phase 2) ---")
    
    broker = AlpacaBroker()
    fetcher = DataFetcher()
    strategy = MacdRsiStrategy()
    sentiment = SentimentAnalyzer()
    
    try:
        account = broker.get_account()
        print(f"Connected to Alpaca! Status: {account.status}, Buying Power: ${account.buying_power}")
    except Exception as e:
        print(f"Failed to connect to Alpaca Broker. Error: {e}")
        return

    print(f"Tracking symbols: {config.SYMBOLS}")
    print("Beginning trading loop. Press Ctrl+C to stop.")
    
    while True:
        try:
            for symbol in config.SYMBOLS:
                df = fetcher.get_historical_data(symbol, days=3)
                if df is None:
                    continue
                    
                signal, current_price = strategy.generate_signals(df)
                
                position = broker.get_position(symbol)
                has_position = position is not None
                
                print(f"[{symbol}] Price: ${current_price:.2f} | Signal: {signal} | Has Position: {has_position}")
                
                if signal == "BUY" and not has_position:
                    print(f"[{symbol}] Math says BUY! Checking real-world news...")
                    
                    # 4. Phase 3: AI Sentiment Veto Check
                    is_safe = sentiment.is_safe_to_trade(symbol)
                    
                    if is_safe:
                        # Calculate Bracket Order Prices
                        take_profit_price = current_price * (1 + config.TAKE_PROFIT_PCT)
                        stop_loss_price = current_price * (1 - config.STOP_LOSS_PCT)
                        
                        print(f"[{symbol}] Executing Bracket BUY order!")
                        broker.place_bracket_order(
                            symbol=symbol, 
                            qty=1, 
                            side=OrderSide.BUY,
                            take_profit_price=take_profit_price,
                            stop_loss_price=stop_loss_price
                        )
                    else:
                        print(f"[{symbol}] Trade cancelled to protect capital.")
                    
                    
                # If the strategy generates a SELL signal before TP/SL is hit, we manually close it.
                elif signal == "SELL" and has_position:
                    print(f"[{symbol}] Strategy SELL signal! Closing position.")
                    qty_to_sell = abs(int(float(position.qty)))
                    broker.place_market_order(symbol, qty=qty_to_sell, side=OrderSide.SELL)
            
            print("Waiting for 60 seconds...")
            time.sleep(60)
            
        except KeyboardInterrupt:
            print("\nStopping Trading Robot.")
            break
        except Exception as e:
            print(f"Unexpected error in trading loop: {e}")
            time.sleep(60)

if __name__ == "__main__":
    main()
