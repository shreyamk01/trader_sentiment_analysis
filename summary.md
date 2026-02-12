# Trader Behavior vs Market Sentiment Analysis

## Objective
Analyze how market sentiment regimes (Fear, Greed, Extreme conditions) relate to trader performance and behavior using historical trading activity and sentiment indicators.

## Methodology
1. Cleaned datasets and standardized timestamps  
2. Merged sentiment data with trades at daily resolution  
3. Constructed trader–day performance metrics:
   * daily PnL
   * trade frequency
   * average trade size  
4. Conducted statistical testing between sentiment groups  
5. Segmented traders by activity level

## Key Insights

### 1. Sentiment Alone Does Not Strongly Predict Profitability
Average PnL was higher during Fear regimes than Greed regimes; however, statistical testing (p = 0.196) indicates that this difference is not statistically significant. This suggests sentiment alone is not a reliable predictor of profitability.

### 2. Traders Are More Active During Fear
Average trades per day increased from about **1134 (Greed)** to **4183 (Fear)**, which shows traders were much more active during fearful market conditions. This pattern suggests that volatile conditions may encourage more frequent participation rather than discourage trading.

### 3. Larger Positions During Fear
Average trade size is highest during Fear regimes, suggesting traders tend to deploy larger positions when markets exhibit fear-driven volatility. This indicates that some participants may interpret fearful markets as opportunity periods rather than purely risk signals.

### 4. Activity Level Strongly Correlates With Profitability
Higher trading activity is associated with higher PnL. In this dataset, high-activity traders generated roughly **6× greater average PnL** than low-activity traders, suggesting participation intensity is more closely linked to performance than sentiment classification alone.

## Strategy Implications

**Insight 1: Activity matters more than sentiment**  
Trader engagement level appears to be a stronger driver of profitability than market sentiment regime.

**Insight 2: Fear markets may create opportunity environments**  
Fear periods coincide with higher trade frequency and larger position sizes, indicating traders may perceive volatility as an opportunity rather than a deterrent.

## Conclusion
Overall, the results suggest trader engagement plays a larger role in performance than sentiment regime alone. While Fear markets coincide with higher activity and larger trade sizes, statistical testing indicates sentiment by itself does not significantly determine profitability.
