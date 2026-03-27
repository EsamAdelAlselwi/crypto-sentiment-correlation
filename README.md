# 🚀 Crypto-Sentiment Correlation Engine

[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

An advanced financial data analysis project exploring the intricate relationship between cryptocurrency prices and general market sentiment, utilizing macroeconomic indicators as sentiment proxies.

---

## 📂 Project Structure

The project is organized according to industry standards to ensure readability and maintainability:

```text
.
├── data/               # Project data
│   └── processed/      # Data after cleaning and feature engineering
├── docs/               # Documentation and static visualizations (for GitHub display)
│   └── correlation_heatmap.png
│   └── price_vs_sentiment.png
│   └── volatility_analysis.png
├── notebooks/          # Jupyter notebooks for exploratory data analysis (EDA)
│   └── Crypto_Sentiment_Analysis.ipynb
├── reports/            # Interactive HTML reports
│   ├── price_vs_sentiment_analysis.html
│   └── volatility_analysis.html
├── src/                # Project source code
│   ├── analyzer.py     # Statistical and analytical engine
│   ├── data_loader.py  # Data fetching from CoinGecko and Yahoo Finance
│   ├── processor.py    # Data cleaning and feature engineering
│   └── visualizer.py   # Generation of interactive and static plots
├── tests/              # Unit tests
├── main.py             # Entry point for running the pipeline
├── requirements.txt    # Required libraries for execution
└── README.md           # Project guide

---

## 🎯 Project Objectives

1.  **Correlation Analysis:** Measure the strength of the relationship between Bitcoin price movements and the S&P 500 index (as a proxy for investor sentiment in traditional markets).
2.  **Advanced Feature Engineering:** Create a "Weighted Sentiment Index" combining price, trading volume, and external indicators.
3.  **Volatility Analysis:** Track market volatility over specific periods to identify risk levels.
4.  **Automated Reporting:** Generate interactive reports allowing analysts to explore data in depth.

---

## 🛠️ Tools Used

*   **Programming Language:** Python 3.11
*   **Data Processing:** `Pandas`, `NumPy`
*   **Data Fetching:** `yfinance` (Yahoo Finance API), `Requests` (CoinGecko API)
*   **Data Visualization:** `Plotly` (interactive plots), `Seaborn` & `Matplotlib` (statistical heatmaps)
*   **Logging:** `Logging` for workflow tracking and error handling.

---

## 📈 Key Insights

> "Analysis revealed a moderate positive correlation between the cryptocurrency market and traditional markets, reinforcing the hypothesis that cryptocurrencies are no longer an isolated asset but are influenced by the overall macroeconomic sentiment."

### 1. Correlation Heatmap
Illustrates the relationships between different variables (price, volume, sentiment index).
![Correlation Heatmap](docs/correlation_heatmap.png)

### 2. Price vs. Weighted Sentiment Index
By integrating trading volume with external sentiment, we observe that the "Weighted Index" often precedes major price movements, making it a powerful predictive tool.
![Price vs. Weighted Sentiment Index ](docs/price_vs_sentiment.png)
---

## ⚙️ Workflow

1.  **Data Extraction:** Fetch cryptocurrency data from CoinGecko and S&P 500 data from Yahoo Finance.
2.  **Preprocessing:** Clean missing values using linear interpolation and standardize dates.
3.  **Feature Engineering:** Calculate daily returns and normalize data (Min-Max Scaling).
4.  **Analysis:** Compute the correlation matrix and generate the weighted index.
5.  **Reporting:** Export plots as interactive HTML files and static images.

---

## 🚀 How to Run

1. **Install Libraries:**
   ```bash
   pip install -r requirements.txt
   ```
2. **Run Analysis:**
   ```bash
   python main.py
   ```
   *Reports will be automatically generated in the `reports/` and `docs/` folders.*

---

## 📧 Contact

Feel free to connect with me to discuss this project or any collaboration opportunities in data analysis:

*   **Email:** [esamalselwi404@gmail.com](mailto:esamalselwi404@gmail.com)
*   **LinkedIn:** [Esam Al-Selwi](https://www.linkedin.com/in/esam-al-selwi-866077374)

---
