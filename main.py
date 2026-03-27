import os
import logging
import pandas as pd
from src.data_loader import CryptoDataLoader
from src.processor import DataProcessor
from src.analyzer import CryptoAnalyzer
from src.visualizer import CryptoVisualizer

# Logging configuration
logging.basicConfig(
    level=logging.INFO, 
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def run_pipeline(coin_id='bitcoin', days=90):
    """
    Run the end-to-end data analysis pipeline.
    """
    logger.info(f"🚀 Starting Crypto-Sentiment Analysis for {coin_id.upper()}")
    
    # Ensure output directories exist
    os.makedirs('reports', exist_ok=True)
    os.makedirs('docs', exist_ok=True)
    os.makedirs('data/processed', exist_ok=True)

    # 1. Data Collection
    loader = CryptoDataLoader()
    crypto_df = loader.get_crypto_prices(coin_id, days)
    # Using S&P 500 as a proxy for general market sentiment
    sentiment_df = loader.get_market_sentiment_proxy('^GSPC', days) 
    
    if crypto_df.empty or sentiment_df.empty:
        logger.error("❌ Data collection failed. Please check your internet connection or API status.")
        return
    
    # 2. Data Processing & Feature Engineering
    processor = DataProcessor()
    crypto_df = processor.clean_data(crypto_df)
    crypto_df = processor.calculate_returns(crypto_df)
    sentiment_df = processor.clean_data(sentiment_df)
    
    # Merge datasets on date
    merged_df = processor.merge_datasets(crypto_df, sentiment_df)
    
    # Normalize features for comparative analysis
    cols_to_norm = ['price', 'volume', 'sentiment_proxy_close']
    merged_df = processor.normalize_features(merged_df, cols_to_norm)
    
    # Save processed data for transparency
    merged_df.to_csv('data/processed/merged_crypto_sentiment.csv')
    
    # 3. Statistical Analysis
    analyzer = CryptoAnalyzer()
    
    # Calculate custom weighted sentiment index
    merged_df['weighted_index'] = analyzer.create_weighted_sentiment_index(merged_df)
    
    # Calculate correlation matrix
    corr_matrix = analyzer.calculate_correlation_matrix(merged_df)
    
    # 4. Visualization & Reporting
    viz = CryptoVisualizer()
    
    # Plot 1: Price vs Weighted Sentiment Index (Interactive HTML)
    fig_price = viz.plot_price_vs_sentiment(merged_df, coin_name=coin_id.capitalize())
    fig_price.write_html("reports/price_vs_sentiment_analysis.html")
    
    # Plot 2: Correlation Heatmap (Static PNG for GitHub/Docs)
    fig_corr = viz.plot_correlation_heatmap(corr_matrix)
    fig_corr.savefig("docs/correlation_heatmap.png", bbox_inches='tight', dpi=300)
    
    # Plot 3: Volatility Analysis (Interactive HTML)
    fig_vol = viz.plot_volatility_analysis(merged_df)
    fig_vol.write_html("reports/volatility_analysis.html")
    
    logger.info("✅ Pipeline completed successfully! Outputs generated in /reports and /docs")
    
    # Terminal Summary
    print("\n" + "="*50)
    print(f"📊 SUMMARY REPORT: {coin_id.upper()}")
    print("="*50)
    corr_val = corr_matrix.loc['price', 'sentiment_proxy_close']
    print(f"🔹 Price-Sentiment Correlation: {corr_val:.4f}")
    print(f"🔹 Latest Weighted Index:      {merged_df['weighted_index'].iloc[-1]:.4f}")
    print(f"🔹 Analysis Period:            {days} Days")
    print("="*50 + "\n")

if __name__ == "__main__":
    # Standard entry point for the analysis
    run_pipeline(coin_id='bitcoin', days=90)
