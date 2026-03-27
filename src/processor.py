import pandas as pd
import numpy as np
import logging

logger = logging.getLogger(__name__)

class DataProcessor:
    """
    Class responsible for data cleaning and engineering.
    """
    
    @staticmethod
    def clean_data(df):
        """
        Clean the DataFrame: handle missing values and normalize data.
        """
        if df.empty:
            return df
            
        # Remove duplicate values
        df = df[~df.index.duplicated(keep='first')]
        
        # Fill missing values using Linear Interpolation
        df = df.interpolate(method='linear')
        
        # Remove any remaining missing values at the beginning or end
        df = df.dropna()
        
        return df

    @staticmethod
    def calculate_returns(df, column='price'):
        """
        Calculate daily returns and volatility.
        """
        if df.empty or column not in df.columns:
            return df
            
        # Calculate Daily Return
        df['daily_return'] = df[column].pct_change()
        
        # Calculate Cumulative Return
        df['cumulative_return'] = (1 + df['daily_return']).fillna(1).cumprod() - 1
        
        # Calculate Rolling Volatility - 7-day window
        df['volatility_7d'] = df['daily_return'].rolling(window=7).std()
        
        return df

    @staticmethod
    def merge_datasets(crypto_df, sentiment_df):
        """
        Merge cryptocurrency data with sentiment data (proxy index).
        """
        if crypto_df.empty or sentiment_df.empty:
            logger.warning("One of the DataFrames is empty, cannot merge.")
            return crypto_df
            
        # Standardize dates (normalize to date only for matching)
        crypto_df.index = crypto_df.index.normalize()
        sentiment_df.index = sentiment_df.index.normalize()
        
        # Merge data (Inner Join to ensure data exists for both sides)
        merged_df = crypto_df.join(sentiment_df, how='inner')
        
        return merged_df

    @staticmethod
    def normalize_features(df, columns):
        """
        Normalize features (Min-Max Scaling) for fair comparison.
        """
        result = df.copy()
        for col in columns:
            if col in result.columns:
                max_val = result[col].max()
                min_val = result[col].min()
                # Avoid division by zero
                if max_val != min_val:
                    result[f'{col}_norm'] = (result[col] - min_val) / (max_val - min_val)
                else:
                    result[f'{col}_norm'] = 0.5
        return result

if __name__ == "__main__":
    # Quick test
    data = {'price': [100, 105, 102, 110, 108]}
    df = pd.DataFrame(data, index=pd.date_range('2023-01-01', periods=5))
    processor = DataProcessor()
    df = processor.calculate_returns(df)
    print(df)
