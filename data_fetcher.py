from alpaca.data.historical import StockHistoricalDataClient
from alpaca.data.requests import StockBarsRequest
from alpaca.data.timeframe import TimeFrame
from alpaca.data.enums import DataFeed
import config
from datetime import datetime, timedelta
import pandas as pd

class DataFetcher:
    def __init__(self):
        self.client = StockHistoricalDataClient(
            config.ALPACA_API_KEY, 
            config.ALPACA_SECRET_KEY
        )
        
    def get_historical_data(self, symbol, days=5):
        """Fetches historical minute data to calculate indicators"""
        end_date = datetime.now()
        start_date = end_date - timedelta(days=days)
        
        request_params = StockBarsRequest(
            symbol_or_symbols=symbol,
            timeframe=TimeFrame.Minute,
            start=start_date,
            end=end_date,
            feed=DataFeed.IEX
        )
        
        try:
            bars = self.client.get_stock_bars(request_params)
            df = bars.df
            # If multi-index (symbol, timestamp), select the symbol
            if isinstance(df.index, pd.MultiIndex):
                df = df.xs(symbol)
            return df
        except Exception as e:
            print(f"[{symbol}] Error fetching data: {e}")
            return None
