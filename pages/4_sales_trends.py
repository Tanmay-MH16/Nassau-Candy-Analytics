import streamlit as st
import plotly.express as px
from dashboard_utils import *

# ==========================================
# PAGE TITLE
# ==========================================

st.title("📈 Sales Trends")

df, c = get_data()

if not c["date"]:
    st.warning("Date column not found.")
    st.stop()

sales = c["sales"]
date_col = c["date"]

data = df.dropna(subset=[date_col]).copy()

if data.empty:
    st.warning("No valid dates found.")
    st.stop()

# ==========================================
# DATE FEATURES
# ==========================================

data["Month"] = data[date_col].dt.to_period("M").astype(str)
data["Year"] = data[date_col].dt.year
data["Quarter"] = data[date_col].dt.to_period("Q").astype(str)

# ==========================================
# MONTHLY SALES TREND
# ==========================================

st.markdown(
    '<div class="section-heading">Monthly Performance</div>',
    unsafe_allow_html=True
)

monthly = (
    data.groupby("Month")[sales]
    .sum()
    .reset_index()
)

fig = px.line(
    monthly,
    x="Month",
    y=sales,
    markers=True,
    text=None
)

fig.update_traces(
    line=dict(color=RED, width=3),
    marker=dict(
        color=GOLD,
        size=9,
        line=dict(color=DARK_RED, width=1)
    ),
    hovertemplate="Month: %{x}<br>Sales: %{y:,.2f}<extra></extra>"
)

fig.update_xaxes(
    title_text="Month",
    tickangle=-35,
    tickmode="auto",
    nticks=12
)

fig.update_yaxes(
    title_text="Total Sales",
    tickformat=",.0f",
    rangemode="tozero"
)

render_chart(fig, "Monthly Sales Trend")

# ==========================================
# YEARLY SALES
# ==========================================

st.markdown(
    '<div class="section-heading">Yearly Performance</div>',
    unsafe_allow_html=True
)

yearly = (
    data.groupby("Year")[sales]
    .sum()
    .reset_index()
)

fig = px.bar(
    yearly,
    x="Year",
    y=sales,
    text_auto=".2s"
)

fig.update_traces(
    marker_color=RED,
    marker_line_color=GOLD,
    marker_line_width=1.5,
    textposition="outside",
    hovertemplate="Year: %{x}<br>Sales: %{y:,.2f}<extra></extra>"
)

fig.update_xaxes(
    title_text="Year",
    type="category"
)

fig.update_yaxes(
    title_text="Total Sales",
    tickformat=",.0f",
    rangemode="tozero"
)

render_chart(fig, "Yearly Sales")

# ==========================================
# QUARTERLY SALES
# ==========================================

st.markdown(
    '<div class="section-heading">Quarterly Performance</div>',
    unsafe_allow_html=True
)

quarterly = (
    data.groupby("Quarter")[sales]
    .sum()
    .reset_index()
)

fig = px.bar(
    quarterly,
    x="Quarter",
    y=sales,
    text_auto=".2s"
)

fig.update_traces(
    marker_color=GOLD,
    marker_line_color=DARK_RED,
    marker_line_width=1,
    textposition="outside",
    hovertemplate="Quarter: %{x}<br>Sales: %{y:,.2f}<extra></extra>"
)

fig.update_xaxes(
    title_text="Quarter",
    type="category"
)

fig.update_yaxes(
    title_text="Total Sales",
    tickformat=",.0f",
    rangemode="tozero"
)

render_chart(fig, "Quarterly Sales")

# ==========================================
# MONTHLY UNITS SOLD
# ==========================================

if c["quantity"]:

    st.markdown(
        '<div class="section-heading">Product Volume</div>',
        unsafe_allow_html=True
    )

    units = (
        data.groupby("Month")[c["quantity"]]
        .sum()
        .reset_index()
    )

    fig = px.area(
        units,
        x="Month",
        y=c["quantity"]
    )

    fig.update_traces(
        line=dict(color=RED, width=3),
        fillcolor="rgba(213,166,66,0.25)",
        hovertemplate="Month: %{x}<br>Units: %{y:,.0f}<extra></extra>"
    )

    fig.update_xaxes(
        title_text="Month",
        tickangle=-35,
        nticks=12
    )

    fig.update_yaxes(
        title_text="Units Sold",
        tickformat=",.0f",
        rangemode="tozero"
    )

    render_chart(fig, "Monthly Units Sold")

# ==========================================
# PRODUCT MARGIN VOLATILITY
# ==========================================

if c.get("profit") and c.get("product") and c.get("sales"):
    st.markdown(
        '<div class="section-heading">Product Margin Volatility</div>',
        unsafe_allow_html=True
    )
    margin_data = data.dropna(subset=[date_col, c["product"], sales, c["profit"]]).copy()
    margin_data["Month"] = margin_data[date_col].dt.to_period("M").astype(str)
    monthly_product = (
        margin_data.groupby([c["product"], "Month"], as_index=False)
        .agg({sales: "sum", c["profit"]: "sum"})
    )
    monthly_product["Monthly Margin (%)"] = (
        monthly_product[c["profit"]] / monthly_product[sales].replace(0, float("nan")) * 100
    )
    volatility = (
        monthly_product.groupby(c["product"])["Monthly Margin (%)"]
        .agg([("Margin Volatility (Std Dev)", "std"), ("Average Monthly Margin (%)", "mean"), ("Months Observed", "count")])
        .reset_index()
        .sort_values("Margin Volatility (Std Dev)", ascending=False)
    )
    st.caption("Margin volatility is measured as the standard deviation of each product's monthly gross margin. Higher values indicate less stable margins; products with fewer than two observed months have no standard deviation.")
    st.dataframe(volatility, use_container_width=True, hide_index=True, column_config={
        "Margin Volatility (Std Dev)": st.column_config.NumberColumn("Margin Volatility (percentage points)", format="%.3f"),
        "Average Monthly Margin (%)": st.column_config.NumberColumn("Average Monthly Margin", format="%.2f%%"),
        "Months Observed": st.column_config.NumberColumn("Months Observed", format="%d")
    })
    if not monthly_product.empty:
        overall_monthly = (
            margin_data.groupby("Month", as_index=False)
            .agg({sales: "sum", c["profit"]: "sum"})
        )
        overall_monthly["Gross Margin (%)"] = overall_monthly[c["profit"]] / overall_monthly[sales].replace(0, float("nan")) * 100
        margin_fig = px.line(overall_monthly, x="Month", y="Gross Margin (%)", markers=True)
        margin_fig.update_traces(line=dict(color=RED, width=3), marker=dict(color=GOLD, size=8))
        render_chart(margin_fig, "Monthly Gross Margin Trend")

