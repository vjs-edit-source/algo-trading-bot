import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Alpaca API Credentials
ALPACA_API_KEY = os.getenv("ALPACA_API_KEY", "YOUR_PAPER_API_KEY")
ALPACA_SECRET_KEY = os.getenv("ALPACA_SECRET_KEY", "YOUR_PAPER_SECRET_KEY")

# Set to False if trading with real money
PAPER_TRADING = True 
ALPACA_BASE_URL = "https://paper-api.alpaca.markets" if PAPER_TRADING else "https://api.alpaca.markets"

# Phase 2 Trading settings
SYMBOLS = ["AAPL", "MSFT", "TSLA", "NVDA", "AMZN", "META", "GOOGL"] # Expanded Stock List
TIMEFRAME = "1Min" 

# Phase 2 Risk Management
STOP_LOSS_PCT = 0.01   # 1% Stop Loss
TAKE_PROFIT_PCT = 0.02 # 2% Take Profit
