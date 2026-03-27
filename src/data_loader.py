import requests
import pandas as pd
import yfinance as yf
from datetime import datetime, timedelta
import logging

# Logging configuration
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class CryptoDataLoader:
    """
    Class responsible for fetching cryptocurrency and related financial data.
    """
    
    def __init__(self):
        self.base_url = "https://api.coingecko.com/api/v3"

    def get_crypto_prices(self, coin_id='bitcoin', days=30):
        """
        Fetch historical price data from CoinGecko.
        
        Args:
            coin_id (str): Coin identifier (e.g., 'bitcoin').
            days (int): Number of previous days.
            
        Returns:
            pd.DataFrame: DataFrame containing prices and timestamps.
        """
        endpoint = f"{self.base_url}/coins/{coin_id}/market_chart"
        params = {
            'vs_currency': 'usd',
            'days': days,
            'interval': 'daily'
        }
        
        try:
            logger.info(f"Fetching price data for {coin_id}...")
            response = requests.get(endpoint, params=params)
            response.raise_for_status()
            data = response.json()
            
            # Extract prices
            prices = data['prices']
            df_prices = pd.DataFrame(prices, columns=['timestamp', 'price'])
            df_prices['timestamp'] = pd.to_datetime(df_prices['timestamp'], unit='ms')
            df_prices.set_index('timestamp', inplace=True)
            
            # Extract trading volumes
            volumes = data['total_volumes']
            df_volumes = pd.DataFrame(volumes, columns=['timestamp', 'volume'])
            df_volumes['timestamp'] = pd.to_datetime(df_volumes['timestamp'], unit='ms')
            df_volumes.set_index('timestamp', inplace=True)
            
            # Merge data
            df = df_prices.join(df_volumes)
            return df
            
        except Exception as e:
            logger.error(f"Error fetching CoinGecko data: {e}")
            return pd.DataFrame()

    def get_market_sentiment_proxy(self, ticker='^GSPC', days=30):
        """
        Use stock market data (S&P 500) as a proxy for general economic sentiment.
        
        Args:
            ticker (str): Ticker symbol (e.g., '^GSPC' for S&P 500).
            days (int): Number of days.
            
        Returns:
            pd.DataFrame: Ticker data.
        """
        try:
            logger.info(f"Fetching sentiment proxy data ({ticker})...")
            end_date = datetime.now()
            start_date = end_date - timedelta(days=days)
            
            data = yf.download(ticker, start=start_date, end=end_date, progress=False)
            # Rename columns for compatibility
            data = data[['Close', 'Volume']]
            data.columns = ['sentiment_proxy_close', 'sentiment_proxy_volume']
            return data
            
        except Exception as e:
            logger.error(f"Error fetching Yahoo Finance data: {e}")
            return pd.DataFrame()

    def get_trending_coins(self):
        """Fetch currently trending coins."""
        endpoint = f"{self.base_url}/search/trending"
        try:
            response = requests.get(endpoint)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            logger.error(f"Error fetching trending coins: {e}")
            return None

if __name__ == "__main__":
    loader = CryptoDataLoader()
    # Quick test
    btc_data = loader.get_crypto_prices('bitcoin', 7)
    print("Bitcoin Data:")
    print(btc_data.head())
    
    market_data = loader.get_market_sentiment_proxy('^GSPC', 7)
    print("\nS&P 500 Data:")
    print(market_data.head())
