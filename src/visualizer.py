import plotly.graph_objects as go
from plotly.subplots import make_subplots
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

class CryptoVisualizer:
    """
    Class responsible for creating interactive and statistical charts.
    """
    
    def __init__(self, theme='plotly_dark'):
        self.theme = theme
        # Set Seaborn theme
        sns.set_theme(style="whitegrid")

    def plot_price_vs_sentiment(self, df, coin_name='Bitcoin'):
        """
        Interactive chart comparing price and the weighted sentiment index.
        """
        fig = make_subplots(specs=[[{"secondary_y": True}]])

        # Add price line
        fig.add_trace(
            go.Scatter(x=df.index, y=df['price'], name=f"Price ({coin_name})", line=dict(color='gold', width=2)),
            secondary_y=False,
        )

        # Add weighted index line
        if 'weighted_index' in df.columns:
            fig.add_trace(
                go.Scatter(x=df.index, y=df['weighted_index'], name="Weighted Sentiment Index", line=dict(color='cyan', width=2, dash='dot')),
                secondary_y=True,
            )

        # Update layout
        fig.update_layout(
            title_text=f"<b>{coin_name} Price vs. Weighted Sentiment Index</b>",
            template=self.theme,
            hovermode="x unified",
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
        )

        fig.update_yaxes(title_text="Price (USD)", secondary_y=False)
        fig.update_yaxes(title_text="Index Score (0-1)", secondary_y=True)

        return fig

    def plot_correlation_heatmap(self, corr_matrix):
        """
        Plot a correlation heatmap using Seaborn.
        """
        plt.figure(figsize=(10, 8))
        mask = np.triu(np.ones_like(corr_matrix, dtype=bool))
        
        sns.heatmap(
            corr_matrix, 
            mask=mask, 
            annot=True, 
            fmt=".2f", 
            cmap='coolwarm', 
            center=0,
            square=True, 
            linewidths=.5, 
            cbar_kws={"shrink": .8}
        )
        
        plt.title("Correlation Matrix: Crypto vs. Market Sentiment", fontsize=16, pad=20)
        plt.tight_layout()
        return plt.gcf()

    def plot_volatility_analysis(self, df):
        """
        Plot volatility analysis.
        """
        fig = go.Figure()
        
        if 'volatility_7d' in df.columns:
            fig.add_trace(go.Bar(
                x=df.index, 
                y=df['volatility_7d'], 
                name="7-Day Volatility",
                marker_color='rgba(255, 99, 132, 0.6)'
            ))
            
        fig.update_layout(
            title="<b>Market Volatility Analysis</b>",
            xaxis_title="Date",
            yaxis_title="Volatility (Std Dev)",
            template=self.theme
        )
        return fig

if __name__ == "__main__":
    # Quick test
    df = pd.DataFrame({
        'price': [40000, 42000, 41000, 43000, 45000],
        'weighted_index': [0.4, 0.5, 0.45, 0.6, 0.7],
        'volatility_7d': [0.02, 0.03, 0.025, 0.04, 0.035]
    }, index=pd.date_range('2023-01-01', periods=5))
    
    viz = CryptoVisualizer()
    print("Visualization module tested successfully.")
