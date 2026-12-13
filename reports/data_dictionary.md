# Data Dictionary

| Field | Description |
|---|---|
| Row ID | Source row identifier |
| Order ID | Order/transaction identifier |
| Order Date | Order date (source format DD-MM-YYYY) |
| Ship Date | Shipment date (source format DD-MM-YYYY) |
| Ship Mode | Shipping service/mode |
| Customer ID | Customer identifier |
| Country/Region | Country or market |
| City | City |
| State/Province | State or province |
| Postal Code | Postal/ZIP code |
| Division | Product division (e.g. Chocolate, Sugar, Other) |
| Region | Sales region |
| Product ID | Product identifier |
| Product Name | Product label (spacing standardized) |
| Sales | Revenue/sales amount |
| Units | Units sold |
| Gross Profit | Gross profit amount |
| Cost | Cost amount |

## Derived metrics
- Gross Margin (%) = Gross Profit / Sales × 100
- Profit per Unit = Gross Profit / Units
- Revenue Contribution (%) = Product Sales / Total Sales × 100
- Profit Contribution (%) = Product Gross Profit / Total Gross Profit × 100
- Product Margin Volatility = standard deviation of monthly product gross-margin percentages
