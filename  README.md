# Trader Behavior Analytics

## Overview
This project analyzes how market sentiment relates to trader performance and behavior using historical trading data and sentiment indicators. The goal is to evaluate whether sentiment regimes influence profitability, trading activity, and position sizing.

## How to Run

Install dependencies:
pip install -r requirements.txt

Run the analysis script:
python analysis.py

Outputs will be generated in:
outputs/

## Dataset
Dataset files were excluded due to size limits.

Place the following files inside a `data/` folder before running:
 * fear_greed_index.csv
 * historical_data.csv

## Outputs Generated

01_daily_metrics.csv → trader-day performance dataset  
02_pnl_by_sentiment.csv → average pnl per sentiment regime  
03_trades_by_sentiment.csv → trade frequency comparison  
04_size_by_sentiment.csv → average position size comparison  
05_pnl_by_activity.csv → pnl across activity levels  
06_pnl_chart.png → visualization of pnl vs sentiment  

## Project Structure
analysis.py → main analysis script  
outputs/ → generated result files  
requirements.txt → dependencies list  

## Tools Used
Python, Pandas, NumPy, SciPy, Matplotlib

## Author
Shreya M K
