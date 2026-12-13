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

render_chart(fig, "Sales by Region")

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

render_chart(fig, "Regional Sales Contribution")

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

# ==========================================
# DIVISION ANALYSIS
# ==========================================

division = find_column(df, ["Division"])
profit = c["profit"]

if division and profit:

    division_df = df.dropna(
        subset=[division, sales, profit]
    ).copy()

    division_df["Gross Margin (%)"] = (
        division_df[profit]
        / division_df[sales].replace(0, float("nan"))
        * 100
    )

    division_df = division_df.dropna(
        subset=["Gross Margin (%)"]
    )

    # ======================================
    # REVENUE VS PROFIT BY DIVISION
    # ======================================

    st.markdown(
        '<div class="section-heading">Revenue vs Profit by Division</div>',
        unsafe_allow_html=True
    )

    division_summary = (
        division_df.groupby(division, as_index=False)
        .agg({
            sales: "sum",
            profit: "sum",
            "Gross Margin (%)": "mean"
        })
    )

    st.markdown("**Division Performance Metrics**")
    st.dataframe(
        division_summary,
        use_container_width=True,
        hide_index=True,
        column_config={
            sales: st.column_config.NumberColumn("Total Revenue", format="%,.2f"),
            profit: st.column_config.NumberColumn("Gross Profit", format="%,.2f"),
            "Gross Margin (%)": st.column_config.NumberColumn("Average Gross Margin", format="%.2f%%")
        }
    )

    comparison = division_summary.melt(
        id_vars=division,
        value_vars=[sales, profit],
        var_name="Financial Metric",
        value_name="Amount"
    )

    comparison["Financial Metric"] = comparison[
        "Financial Metric"
    ].replace({
        sales: "Revenue",
        profit: "Gross Profit"
    })

    fig = px.bar(
        comparison,
        x=division,
        y="Amount",
        color="Financial Metric",
        barmode="group",
        text_auto=".2s",
        color_discrete_map={
            "Revenue": RED,
            "Gross Profit": GOLD
        },
        hover_data={
            "Amount": ":,.2f"
        }
    )

    fig.update_layout(
        xaxis_title="Division",
        yaxis_title="Amount",
        legend_title="Metric"
    )

    render_chart(fig, "Revenue and Gross Profit Comparison")

    # ======================================
    # GROSS MARGIN DISTRIBUTION BY DIVISION
    # ======================================

    st.markdown(
        '<div class="section-heading">Gross Margin Distribution by Division</div>',
        unsafe_allow_html=True
    )

    fig = px.box(
        division_df,
        x=division,
        y="Gross Margin (%)",
        color=division,
        points="outliers",
        color_discrete_sequence=[
            RED,
            GOLD,
            DARK_RED
        ],
        hover_data=[sales, profit]
    )

    fig.update_layout(
        xaxis_title="Division",
        yaxis_title="Gross Margin (%)",
        showlegend=False
    )

    render_chart(fig, "Gross Margin Distribution Across Divisions")

    st.caption(
        "Each box shows the distribution of transaction-level "
        "gross margins within a division. Points outside the "
        "whiskers indicate potential outliers."
    )

else:

    st.warning(
        "Division or Gross Profit column was not found. "
        "Division analysis could not be generated."
    )