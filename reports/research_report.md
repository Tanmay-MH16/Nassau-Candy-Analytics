# Research Report Draft
## Product Line Profitability & Margin Performance Analysis — Nassau Candy

### 1. Objective
Analyze Nassau Candy's sales records to understand product profitability, gross-margin performance, division results, regional contribution, cost patterns and time-based trends. The report is based on the cleaned dataset supplied for this project.

### 2. Dataset description
The dataset contains **10,194 rows** and **18 source columns**, covering **2024-01-02 to 2025-12-31**. It includes order and ship dates, order/customer identifiers, shipping mode, geography, division, product identifiers/names, sales, units, gross profit and cost. It contains 15 distinct products, 8,549 distinct orders, 5,044 customers, 4 regions and 2 countries/markets.

### 3. Data preparation and validation
- Parsed `Order Date` and `Ship Date` using day-first date handling because the source uses DD-MM-YYYY formatting.
- Standardized product-name spacing around hyphens and normalized division-label whitespace/capitalization.
- Converted Sales, Units, Gross Profit and Cost to numeric values for calculations.
- Checked arithmetic consistency: **0** records differ from Sales − Cost by more than 0.01.
- Checked invalid values: Sales <= 0: **0**; Gross Profit <= 0: **0**; Units <= 0: **0**.
- Missing values after type conversion: **0**.

### 4. KPI definitions
- **Gross Margin (%)** = Gross Profit / Sales × 100.
- **Profit per Unit** = Gross Profit / Units.
- **Revenue Contribution (%)** = Product Sales / Total Sales × 100.
- **Profit Contribution (%)** = Product Gross Profit / Total Gross Profit × 100.
- **Margin Volatility** = standard deviation of a product's monthly gross-margin percentages.

### 5. Overall performance
- Total sales: **$141,783.63**.
- Total gross profit: **$93,442.80**.
- Total cost: **$48,340.83**.
- Units sold: **38,654**.
- Weighted gross margin: **65.91%**.
- Gross profit per unit (aggregate): **$2.42**.

### 6. Product and division analysis
Top products by sales:
- Wonka Bar - Triple Dazzle Caramel: $28,485.00
- Wonka Bar - Scrumdiddlyumptious: $27,874.80
- Wonka Bar - Milk Chocolate: $26,867.75

Division totals:

| Division | Sales | Gross Profit | Units |
|---|---:|---:|---:|
| Chocolate | $131,692.90 | $88,824.62 | 37,275 |
| Other | $9,663.25 | $4,333.45 | 1,242 |
| Sugar | $427.48 | $284.73 | 137 |

The division comparison and margin-distribution charts are available in the Regional Analysis page. Product-level revenue/profit contribution, Pareto concentration, product margin leaderboard and cost-versus-sales diagnostics are available in Product Intelligence.

### 7. Time-series and margin volatility
Across the 24 observed months, monthly aggregate gross margin ranged from **64.54%** to **66.75%**, with a standard deviation of **0.525 percentage points**. The Sales Trends page includes monthly, quarterly and yearly sales, units sold, monthly margin trend and product-level monthly margin volatility.

### 8. Interactive dashboard
The dashboard provides global division, region, country, shipping and product filters; product search; an order-date range slider; and a margin-risk threshold with an optional low-margin-only filter. Charts support scroll zoom, drag-to-zoom and double-click reset.

### 9. Factory analysis limitation
The supplied 18-column dataset does not contain manufacturing factory names or factory coordinates. The project folder includes a blank factory mapping template. Product-factory correlation and a factory location map must be populated from the official factory mapping and coordinate information; no assignments or locations have been assumed.

### 10. Business recommendations
1. Review products with comparatively low gross margins and high total costs using the cost-diagnostic view.
2. Use product contribution/Pareto results to identify products that account for a large share of revenue and gross profit.
3. Compare division margin distributions rather than relying only on sales totals.
4. Monitor product-level margin volatility over time and investigate products with unstable monthly margins.
5. Complete the factory analysis only after receiving the authoritative product-to-factory mapping and factory coordinates.

### 11. Conclusion
The dashboard consolidates product, division, regional and time-series profitability analysis in one interactive application. Findings should be reviewed alongside the full charts and the official internship brief before final submission. This report is a draft and should be proofread and supplemented with screenshots/figures exported from the final deployed dashboard.
