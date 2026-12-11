import streamlit as st
import plotly.express as px
from dashboard_utils import *

# ==========================================
# PAGE TITLE
# ==========================================

st.title("🍫 Product Intelligence")

df, c = get_data()

if not c["product"]:
    st.warning("Product column not found.")
    st.stop()

product = c["product"]
sales = c["sales"]

# ==========================================
# PRODUCT SALES DATA
# ==========================================

data = (
    df.groupby(product, as_index=False)[sales]
    .sum()
    .sort_values(sales, ascending=False)
)

if data.empty:
    st.warning("No product data available.")
    st.stop()

# ==========================================
# KPI METRICS
# ==========================================

st.markdown(
    '<div class="section-heading">Product Performance</div>',
    unsafe_allow_html=True
)

a, b = st.columns(2)

with a:
    metric(
        "Unique Products",
        f"{df[product].nunique():,}"
    )

with b:
    metric(
        "Highest Product Sales",
        f"{data[sales].max():,.2f}"
    )

# ==========================================
# TOP 10 PRODUCTS BY SALES
# ==========================================

st.markdown(
    '<div class="section-heading">Sales Rankings</div>',
    unsafe_allow_html=True
)

top_products = (
    data.head(10)
    .sort_values(sales, ascending=True)
)

fig = px.bar(
    top_products,
    x=sales,
    y=product,
    orientation="h",
    text_auto=".2s"
)

fig.update_traces(
    marker=dict(
        color=RED,
        line=dict(color=GOLD, width=1)
    ),
    textposition="outside",
    hovertemplate=(
        "Product: %{y}<br>"
        "Sales: %{x:,.2f}"
        "<extra></extra>"
    ),
    cliponaxis=False
)

fig.update_xaxes(
    title_text="Total Sales",
    tickformat=",.0f",
    rangemode="tozero"
)

fig.update_yaxes(
    title_text="Product",
    automargin=True
)

st.plotly_chart(
    chart_layout(fig, "Top 10 Products by Sales"),
    use_container_width=True
)

# ==========================================
# TOP PRODUCTS BY PROFIT
# ==========================================

if c["profit"]:

    st.markdown(
        '<div class="section-heading">Profit Rankings</div>',
        unsafe_allow_html=True
    )

    profit_data = (
        df.groupby(product, as_index=False)[c["profit"]]
        .sum()
        .sort_values(c["profit"], ascending=False)
        .head(10)
        .sort_values(c["profit"], ascending=True)
    )

    fig = px.bar(
        profit_data,
        x=c["profit"],
        y=product,
        orientation="h",
        text_auto=".2s"
    )

    fig.update_traces(
        marker=dict(
            color=GOLD,
            line=dict(color=DARK_RED, width=1)
        ),
        textposition="outside",
        hovertemplate=(
            "Product: %{y}<br>"
            "Profit: %{x:,.2f}"
            "<extra></extra>"
        ),
        cliponaxis=False
    )

    fig.update_xaxes(
        title_text="Total Profit",
        tickformat=",.0f",
        rangemode="tozero"
    )

    fig.update_yaxes(
        title_text="Product",
        automargin=True
    )

    st.plotly_chart(
        chart_layout(fig, "Top 10 Products by Profit"),
        use_container_width=True
    )

# ==========================================
# PRODUCT PERFORMANCE TABLE
# ==========================================

st.markdown(
    '<div class="section-heading">Product Performance Table</div>',
    unsafe_allow_html=True
)

table_data = data.copy()

st.dataframe(
    table_data,
    use_container_width=True,
    hide_index=True,
    column_config={
        product: st.column_config.TextColumn(
            "Product Name",
            width="large"
        ),
        sales: st.column_config.NumberColumn(
            "Total Sales",
            format="%,.2f"
        )
    }
)