import pandas as pd
import numpy as np
import logging

logger = logging.getLogger(__name__)

class CryptoAnalyzer:
    """
    Class responsible for statistical analysis and index building.
    """
    
    @staticmethod
    def calculate_correlation_matrix(df):
        """
        Calculate the correlation matrix between all numeric variables.
        """
        if df.empty:
            return pd.DataFrame()
        
        # Select only numeric columns
        numeric_df = df.select_dtypes(include=[np.number])
        return numeric_df.corr()

    @staticmethod
    def create_weighted_sentiment_index(df, price_weight=0.6, volume_weight=0.2, sentiment_weight=0.2):
        """
        Create a weighted index combining price, volume, and the sentiment proxy index.
        
        Args:
            df (pd.DataFrame): Merged and normalized DataFrame.
            price_weight (float): Price weight.
            volume_weight (float): Trading volume weight.
            sentiment_weight (float): Sentiment proxy index weight.
            
        Returns:
            pd.Series: Resulting weighted index.
        """
        # Ensure normalized versions exist
        required_cols = ['price_norm', 'volume_norm', 'sentiment_proxy_close_norm']
        for col in required_cols:
            if col not in df.columns:
                logger.error(f"Column {col} is missing. Please normalize data first.")
                return pd.Series()
        
        # Calculate Weighted Index
        weighted_index = (
            df['price_norm'] * price_weight +
            df['volume_norm'] * volume_weight +
            df['sentiment_proxy_close_norm'] * sentiment_weight
        )
        
        return weighted_index

    @staticmethod
    def detect_anomalies(df, column='daily_return', threshold=2):
        """
        Detect anomalies in returns using standard deviation.
        """
        if df.empty or column not in df.columns:
            return pd.DataFrame()
            
        mean = df[column].mean()
        std = df[column].std()
        
        # Identify points exceeding the threshold (Z-score)
        anomalies = df[np.abs(df[column] - mean) > (threshold * std)]
        return anomalies

if __name__ == "__main__":
    # Quick test
    data = {
        'price_norm': [0.1, 0.2, 0.4, 0.3, 0.5],
        'volume_norm': [0.5, 0.4, 0.6, 0.7, 0.8],
        'sentiment_proxy_close_norm': [0.2, 0.3, 0.5, 0.4, 0.6]
    }
    df = pd.DataFrame(data)
    analyzer = CryptoAnalyzer()
    idx = analyzer.create_weighted_sentiment_index(df)
    print("Weighted Index:")
    print(idx)
