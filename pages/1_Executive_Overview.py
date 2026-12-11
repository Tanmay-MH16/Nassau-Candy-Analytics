import streamlit as st
import plotly.express as px
from dashboard_utils import *

# ==========================================
# PAGE TITLE
# ==========================================

st.title("🏠 Executive Overview")

df, c = get_data()

sales = c["sales"]
profit = c["profit"]

# ==========================================
# BUSINESS PERFORMANCE CALCULATIONS
# ==========================================

total_sales = df[sales].sum()

total_profit = (
    df[profit].sum()
    if profit else 0
)

orders = (
    df[c["order"]].nunique()
    if c["order"] else len(df)
)

customers = (
    df[c["customer"]].nunique()
    if c["customer"] else 0
)

margin = (
    total_profit / total_sales * 100
    if total_sales else 0
)

# ==========================================
# KPI CARDS
# ==========================================

st.markdown(
    '<div class="section-heading">Business Performance</div>',
    unsafe_allow_html=True
)

a, b, d, e = st.columns(4)

with a:
    metric("Total Sales", f"{total_sales:,.2f}")

with b:
    metric("Total Profit", f"{total_profit:,.2f}")

with d:
    metric("Total Orders", f"{orders:,}")

with e:
    metric("Gross Margin", f"{margin:.2f}%")

# ==========================================
# PRODUCT AND REGION ANALYSIS
# ==========================================

st.markdown(
    '<div class="section-heading">Sales Intelligence</div>',
    unsafe_allow_html=True
)

a, b = st.columns(2)

# TOP PRODUCTS

with a:

    if c["product"]:

        top = (
            df.groupby(c["product"])[sales]
            .sum()
            .nlargest(10)
            .reset_index()
            .sort_values(sales, ascending=True)
        )

        fig = px.bar(
            top,
            x=sales,
            y=c["product"],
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
            chart_layout(fig, "Top 10 Products"),
            use_container_width=True
        )

# REGIONAL CONTRIBUTION

with b:

    if c["region"]:

        region = (
            df.groupby(c["region"], as_index=False)[sales]
            .sum()
            .sort_values(sales, ascending=False)
        )

        fig = px.pie(
            region,
            names=c["region"],
            values=sales,
            hole=0.5,
            color_discrete_sequence=[
                RED,
                GOLD,
                DARK_RED,
                "#C77B45",
                "#E8C98A"
            ]
        )

        fig.update_traces(
            textposition="outside",
            textinfo="label+percent",
            marker=dict(
                line=dict(color="#FFFFFF", width=2)
            ),
            hovertemplate=(
                "Region: %{label}<br>"
                "Sales: %{value:,.2f}<br>"
                "Contribution: %{percent}"
                "<extra></extra>"
            )
        )

        st.plotly_chart(
            chart_layout(fig, "Sales by Region"),
            use_container_width=True
        )

# ==========================================
# MONTHLY SALES TREND
# ==========================================

if c["date"]:

    st.markdown(
        '<div class="section-heading">Sales Trend Analysis</div>',
        unsafe_allow_html=True
    )

    monthly = (
        df.dropna(subset=[c["date"]])
        .copy()
    )

    monthly["Month"] = (
        monthly[c["date"]]
        .dt.to_period("M")
        .astype(str)
    )

    monthly = (
        monthly.groupby("Month")[sales]
        .sum()
        .reset_index()
    )

    if not monthly.empty:

        fig = px.line(
            monthly,
            x="Month",
            y=sales,
            markers=True
        )

        fig.update_traces(
            line=dict(color=RED, width=3),
            marker=dict(
                color=GOLD,
                size=9,
                line=dict(color=DARK_RED, width=1)
            ),
            hovertemplate=(
                "Month: %{x}<br>"
                "Sales: %{y:,.2f}"
                "<extra></extra>"
            )
        )

        fig.update_xaxes(
            title_text="Month",
            tickangle=-35,
            nticks=12
        )

        fig.update_yaxes(
            title_text="Total Sales",
            tickformat=",.0f",
            rangemode="tozero"
        )

        st.plotly_chart(
            chart_layout(fig, "Monthly Sales Trend"),
            use_container_width=True
        )