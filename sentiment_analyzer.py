from alpaca.data.historical.news import NewsClient
from alpaca.data.requests import NewsRequest
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
import config

class SentimentAnalyzer:
    def __init__(self):
        self.client = NewsClient(config.ALPACA_API_KEY, config.ALPACA_SECRET_KEY)
        self.analyzer = SentimentIntensityAnalyzer()
        
    def is_safe_to_trade(self, symbol):
        """
        Fetches recent news and analyzes sentiment.
        Returns False if sentiment is heavily negative, True otherwise.
        """
        try:
            # Get the last 3 news articles for the stock
            request_params = NewsRequest(symbols=symbol, limit=3) 
            news = self.client.get_news(request_params)
            
            if not news.news:
                return True # No news is good news
                
            total_sentiment = 0.0
            
            for article in news.news:
                headline = article.headline
                # Calculate sentiment compound score (-1.0 to 1.0)
                score = self.analyzer.polarity_scores(headline)['compound']
                total_sentiment += score
                print(f"   📰 [{symbol} News] {headline} | Sentiment: {score:.2f}")
                
            avg_sentiment = total_sentiment / len(news.news)
            
            # Veto the trade if average sentiment is highly negative
            if avg_sentiment < -0.15:
                print(f"   ❌ [{symbol}] VETO: News sentiment is highly negative ({avg_sentiment:.2f})")
                return False
                
            print(f"   ✅ [{symbol}] News sentiment is safe ({avg_sentiment:.2f})")
            return True
            
        except Exception as e:
            print(f"   ⚠️ [{symbol}] Error fetching news: {e}")
            return True # Default to True if API fails so the bot keeps running
