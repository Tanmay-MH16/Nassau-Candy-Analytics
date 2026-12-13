# Nassau Candy — Executive Summary

## Product Line Profitability & Margin Performance Analysis

**Dataset:** 10,194 records · 15 products · 2024-01-02 to 2025-12-31

### Performance at a glance
- **Sales:** $141,783.63
- **Gross profit:** $93,442.80
- **Weighted gross margin:** 65.91%
- **Units sold:** 38,654
- **Gross profit per unit:** $2.42

### What the analysis provides
The Streamlit dashboard combines an executive overview with product profitability, regional/division comparison, sales trends, margin volatility, cost diagnostics and a searchable data explorer. Product-level revenue and profit contribution and Pareto analysis help identify the products that contribute most to business results.

### Data checks
The included dataset was standardized for product-name spacing and division labels. Dates are parsed using day-first handling. In the supplied records, Sales ≤ 0: 0; Gross Profit ≤ 0: 0; Units ≤ 0: 0; Sales − Cost − Gross Profit mismatches above 0.01: 0.

### Recommended management focus
1. Review lower-margin products and the cost patterns highlighted by the dashboard.
2. Track monthly product margins to identify unstable profitability.
3. Compare divisions using both revenue and gross margin, not sales alone.
4. Use revenue/profit contribution to prioritize key products.

**Important limitation:** Factory-product correlation and factory mapping are pending because the supplied dataset does not include factory assignments or coordinates. The blank mapping template is included for completion when official data is available.
