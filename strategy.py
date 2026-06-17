import pandas as pd
import pandas_ta as ta

class MacdRsiStrategy:
    def __init__(self):
        pass

    def generate_signals(self, df: pd.DataFrame):
        """
        Calculates MACD, RSI, and Bollinger Bands.
        Returns a tuple: (Signal, Current_Price)
        """
        if df is None or df.empty or len(df) < 50:
            return "HOLD", 0.0
            
        # Calculate Indicators
        df.ta.macd(append=True)
        df.ta.rsi(length=14, append=True)
        df.ta.bbands(length=20, std=2, append=True) # Adds Bollinger Bands
        
        last_row = df.iloc[-1]
        prev_row = df.iloc[-2]
        
        current_price = last_row["close"]
        
        macd_col = "MACD_12_26_9"
        signal_col = "MACDs_12_26_9"
        rsi_col = "RSI_14"
        bb_lower_col = "BBL_20_2.0_2.0"
        
        if not all(col in df.columns for col in [macd_col, signal_col, rsi_col, bb_lower_col]):
            return "HOLD", current_price
            
        macd_current = last_row[macd_col]
        signal_current = last_row[signal_col]
        macd_prev = prev_row[macd_col]
        signal_prev = prev_row[signal_col]
        rsi_current = last_row[rsi_col]
        bb_lower = last_row[bb_lower_col]
        
        # BUY LOGIC: MACD crosses ABOVE signal AND RSI < 60 AND Price is near/below Lower Bollinger Band
        # Price is "near" lower band if it's within 0.5% of it, or below it.
        price_near_lower_band = current_price <= (bb_lower * 1.005)
        
        if (macd_prev < signal_prev) and (macd_current > signal_current) and (rsi_current < 60) and price_near_lower_band:
            return "BUY", current_price
            
        # SELL LOGIC: MACD crosses BELOW signal AND RSI > 40
        elif (macd_prev > signal_prev) and (macd_current < signal_current) and (rsi_current > 40):
            return "SELL", current_price
            
        return "HOLD", current_price
