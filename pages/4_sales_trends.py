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

st.plotly_chart(
    chart_layout(fig, "Monthly Sales Trend"),
    use_container_width=True
)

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

st.plotly_chart(
    chart_layout(fig, "Yearly Sales"),
    use_container_width=True
)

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

st.plotly_chart(
    chart_layout(fig, "Quarterly Sales"),
    use_container_width=True
)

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

    st.plotly_chart(
        chart_layout(fig, "Monthly Units Sold"),
        use_container_width=True
    )