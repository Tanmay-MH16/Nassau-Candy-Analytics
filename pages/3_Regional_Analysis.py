import streamlit as st
import plotly.express as px
from dashboard_utils import *

# ==========================================
# PAGE TITLE
# ==========================================

st.title("🌍 Regional Analysis")

df, c = get_data()

if not c["region"]:
    st.warning("Region column not found.")
    st.stop()

region = c["region"]
sales = c["sales"]

# ==========================================
# REGIONAL DATA
# ==========================================

data = (
    df.groupby(region, as_index=False)[sales]
    .sum()
    .sort_values(sales, ascending=False)
)

if data.empty:
    st.warning("No regional sales data available.")
    st.stop()

# ==========================================
# KPI METRICS
# ==========================================

a, b = st.columns(2)

with a:
    metric(
        "Active Regions",
        f"{data[region].nunique():,}"
    )

with b:
    metric(
        "Highest Regional Sales",
        f"{data[sales].max():,.2f}"
    )

# ==========================================
# SALES BY REGION
# ==========================================

st.markdown(
    '<div class="section-heading">Regional Sales Performance</div>',
    unsafe_allow_html=True
)

fig = px.bar(
    data,
    x=region,
    y=sales,
    text_auto=".2s"
)

fig.update_traces(
    marker=dict(
        color=RED,
        line=dict(color=GOLD, width=1.5)
    ),
    textposition="outside",
    hovertemplate=(
        "Region: %{x}<br>"
        "Sales: %{y:,.2f}"
        "<extra></extra>"
    ),
    cliponaxis=False
)

fig.update_xaxes(
    title_text="Region",
    type="category"
)

fig.update_yaxes(
    title_text="Total Sales",
    tickformat=",.0f",
    rangemode="tozero"
)

st.plotly_chart(
    chart_layout(fig, "Sales by Region"),
    use_container_width=True
)

# ==========================================
# REGIONAL SALES CONTRIBUTION
# ==========================================

st.markdown(
    '<div class="section-heading">Regional Contribution</div>',
    unsafe_allow_html=True
)

fig = px.pie(
    data,
    names=region,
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
        line=dict(
            color="#FFFFFF",
            width=2
        )
    ),
    hovertemplate=(
        "Region: %{label}<br>"
        "Sales: %{value:,.2f}<br>"
        "Contribution: %{percent}"
        "<extra></extra>"
    )
)

st.plotly_chart(
    chart_layout(fig, "Regional Sales Contribution"),
    use_container_width=True
)

# ==========================================
# COUNTRY PERFORMANCE
# ==========================================

if c["country"]:

    st.markdown(
        '<div class="section-heading">Country Performance</div>',
        unsafe_allow_html=True
    )

    country = (
        df.groupby(c["country"], as_index=False)[sales]
        .sum()
        .sort_values(sales, ascending=False)
    )

    st.dataframe(
        country,
        use_container_width=True,
        hide_index=True,
        column_config={
            c["country"]: st.column_config.TextColumn(
                "Country",
                width="medium"
            ),
            sales: st.column_config.NumberColumn(
                "Total Sales",
                format="%,.2f"
            )
        }
    )
    